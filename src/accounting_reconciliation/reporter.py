import logging
from decimal import Decimal
from openpyxl import load_workbook
from openpyxl.styles import PatternFill
from pathlib import Path
from datetime import date
from .database import get_connection
from .query_loader import load_query
from .report_writer import ReportWriter

gl_query = load_query("get_gl_statements_with_statements.sql")
payments_query = load_query("get_payments_with_dates.sql")
refund_query = load_query("get_refunds.sql")

#BREAK DOWN INPUT INTO MONTH AND YEAR TO AUTOMATICALLY NAME FOLDER RECON GOES INTO

project_dir = Path(__file__).resolve().parent
#path to our excel template
template_path = project_dir / "templates" / "monthly_osp_reconciliation_template.xlsx"

def report_builder(reconciliation_id):

    print(f"Retrieving statements for {reconciliation_id}")

    recon_queue = []

    file_name = f"{reconciliation_id[:3]} {reconciliation_id[3:]} OSP Transactions (JD)"
    print(f"File Name: {file_name}")
    output_path = project_dir / "templates" / file_name

    print("Starting database connection")

    #begin writing values into template
    writer = ReportWriter(template_path, output_path)

    writer.write_refund
    writer.write_statement_total

    with get_connection() as conn:
        cursor = conn.cursor()

        # Query 1: Retrieve GL statements
        print("Executing GL query")
        cursor.execute(gl_query, reconciliation_id)

        print("Query executed")
        statements = cursor.fetchall()

        print("Looping through statements dataset")

        # Query 2: Retrieve payments for each statement
        for statement in statements:
            current_statement = statement[1]
            current_start_date = statement[2]
            current_end_date = statement[3]
            current_fee = Decimal(str(statement[4]))
            current_total = Decimal(str(statement[5]))
            current_statement_date = statement[6]

            print(f"Current statement: {current_statement}")
            print(f"Current start date: {current_start_date}")
            print(f"Current end date: {current_end_date}")
            print(f"Current fee: {current_fee}")
            print(f"Current total: {current_total}")
            print(f"Current statement date: {current_statement_date}")

            print("Executing payments query")

            cursor.execute(
                payments_query,
                current_start_date,
                current_end_date
            )

            payments = cursor.fetchall()
            print(payments)

            recon_queue.append({
                "statement_id": current_statement,
                "start_date": current_start_date,
                "end_date": current_end_date,
                "fee": current_fee,
                "total": current_total,
                "statement_date": current_statement_date,
                "payments": payments
            })

            print("_" * 100)
            print(" REFUNDS ")
            print("_" * 100)
            #execute refunds query
            cursor.execute(refund_query, current_start_date, current_end_date)
            refunds = cursor.fetchall()
            print(refunds)

            calculated_total_payments = Decimal(str("0.00"))
            calculated_total_refunds = Decimal(str("0.00"))

            for payment in payments:
                calculated_total_payments += Decimal(str(payment[6]))
                writer.write_payment(payment, current_statement, current_statement)
            print(f"Total of payments: {calculated_total_payments}")

            for refund in refunds:
                calculated_total_refunds += Decimal(str(refund[6]))
                writer.write_refund(refund, current_statement, current_statement)
            print(f"Total of refunds: {calculated_total_refunds}")

            calculated_total = ((calculated_total_payments - calculated_total_refunds) + current_fee)

            print(f"calculated total: {calculated_total}")
            print(f"Actual total: {current_total}")

            total_diff = Decimal(str(calculated_total - current_total))

            print(f"Total difference: {total_diff}")
            print(f"Current fee: {current_fee}")
            if total_diff == Decimal("0.01"):
                current_fee -= Decimal("0.01")
            elif total_diff == Decimal("-0.01"):
                current_fee += Decimal("0.01")

            print(f"New current fee: {current_fee}")

            print("_" * 150)
            print(" ")
    #print(f"Payments reconciled: {recon_queue}")
    return recon_queue
