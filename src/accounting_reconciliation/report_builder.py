import logging
from pathlib import Path
from decimal import Decimal
from .report_writer import ReportWriter
from .reconciliator import *
from .data_retriever import *
from .date_converter import *
from .file_manager import *
from .osms_report_writer import OsmsReportWriter

project_dir = Path(__file__).resolve().parent
#path to our excel template
osp_template_path = project_dir / "templates" / "monthly_osp_reconciliation_template.xlsx"
osms_template_path = project_dir / "templates" / "monthly_osms_reconciliation_template.xlsx"

months_dict = {
    "JAN": "January",
    "FEB": "February",
    "MAR": "March",
    "APR": "April",
    "MAY": "May",
    "JUN": "June",
    "JUL": "July",
    "AUG": "August",
    "SEP": "September",
    "OCT": "October",
    "NOV": "November",
    "DEC": "December"
}

#builds our report
def report_builder(reconciliation_id):

    print(f"Retrieving statements for {reconciliation_id}")

    #breaks down user input into month and year
    recon_year_half = reconciliation_id[3:]
    print(f"Report year: {recon_year_half}")

    recon_month_half = reconciliation_id [:3]
    print(f"Report month: {recon_month_half}")

    report_month_full = months_dict[recon_month_half]
    print(f"Report full month name: {report_month_full}")

    #creates file names for our reports
    osp_file_name = f"{report_month_full} {recon_year_half} OSP Transactions (JD).xlsx"
    print(f"OSP file Name: {osp_file_name}")
    osp_output_path = project_dir / "reports" / osp_file_name

    osms_file_name = f"{report_month_full} {recon_year_half} OSMS Reconciliation (JD).xlsx"
    print(f"OSMS file Name: {osms_file_name}")
    osms_output_path = project_dir / "reports" / osms_file_name

    #create our report objects
    osp_writer = ReportWriter(osp_template_path, osp_output_path)
    osms_writer = OsmsReportWriter(osms_template_path, osms_output_path)

    #tuple to hold out statements along with their basic info
    statements = get_statements(reconciliation_id)
    for statement in statements:
        print(f"Statements: {statement}")

    #get report start date to populate report headings
    report_start_date = convert_date(statements[0][2])
    print(f"Report start date: {report_start_date}")

    #get report end date to populate report headings
    report_end_date = convert_date(statements[-1][3])
    print(f"Report end date: {report_end_date}")

    #get report month and year to be readable in report heading
    report_month = f"{months_dict[reconciliation_id[:3]]} {reconciliation_id[3:]}"
    print(f"Report month: {report_month}")

    #fill in header/footer/headings for our reports
    osp_writer.format_header_footer(report_start_date, report_end_date, report_month) 
    osms_writer.write_report_heading(report_start_date, report_end_date, report_month)

    #statements whose allocations don't balance against the statement total
    unbalanced_statements = []

    #begin looping through our statements to handle their payments and info one by one
    for statement in statements:
        current_statement = statement[1]
        current_start_date = statement[2]
        current_end_date = statement[3]
        current_fee = Decimal(str(statement[4]))
        current_total = Decimal(str(statement[5]))
        current_statement_date = statement[6]

        #print(f"Current statement: {current_statement}")
        #print(f"Current start date: {current_start_date}")
        #print(f"Current end date: {current_end_date}")
        #print(f"Current fee: {current_fee}")
        #print(f"Current total: {current_total}")
        #print(f"Current statement date: {current_statement_date}")

        print("Getting payments:")
        payments = get_payments(current_start_date, current_end_date)
        for payment in payments:
            allocation = get_allocation(payment[2])
            osp_writer.write_payment(
                payment,
                current_statement_date,
                current_statement,
                allocation
            )
            print(payment)

        print("Getting refunds:")
        print(" REFUNDS ")
        print("_" * 100)
        refunds = get_refunds(current_start_date, current_end_date)
        for refund in refunds:
            allocation = get_allocation(refund[2], -1)
            osp_writer.write_refund(
                refund,
                current_statement_date,
                current_statement,
                allocation
            )
        print("_" * 100)

        print("_" * 150)
        print(" ")
        #print(f"Payments reconciled: {recon_queue}")

        print("Totals summary")
        print("_" * 100)

        payment_total = get_payments_total(payments)
        refund_total = get_refunds_total(refunds)
        statement_total = get_statement_total(statement)

        actual_fee = fee_adjustor(
            statement,
            payment_total,
            refund_total
        )

        osp_writer.write_fee(actual_fee)

        allocation_totals = get_allocation_totals(
            payments,
            refunds,
            actual_fee
        )

        print(f"Allocation Totals: {allocation_totals}")

        #check that revenue + liability accounts for the statement total
        allocation_difference, is_balanced = check_allocation_balance(
            statement_total,
            allocation_totals
        )

        if not is_balanced:
            warning = (
                f"Statement {current_statement} out of balance: "
                f"allocations differ from statement total {statement_total} "
                f"by {allocation_difference}"
            )
            print(f"WARNING: {warning}")
            logging.warning(warning)
            unbalanced_statements.append((current_statement, allocation_difference))

        osp_writer.write_statement_total(
            statement_total,
            allocation_totals,
            discrepancy=None if is_balanced else allocation_difference
        )

        print("_" * 100)

        osms_writer.write_statement_info(statement, allocation_totals)

    osp_writer.write_grand_total()
    osp_writer.save()

    osms_writer.write_report_totals(
        report_total=osp_writer.grand_amount,
        revenue_total=osp_writer.grand_revenue,
        liabilities_total=osp_writer.grand_liability
    )

    osms_writer.write_generation_date()
    osms_writer.save()

    #summary of any statements that failed the allocation balance check
    print("_" * 100)
    if unbalanced_statements:
        print(f"WARNING: {len(unbalanced_statements)} statement(s) out of balance:")
        for statement_id, difference in unbalanced_statements:
            print(f"  Statement {statement_id}: difference {difference}")
    else:
        print("All statements balanced.")
    return
