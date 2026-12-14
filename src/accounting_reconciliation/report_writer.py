from pathlib import Path
from openpyxl import load_workbook
from openpyxl.styles import PatternFill
from openpyxl.styles import Border, Side
from decimal import Decimal
from copy import copy
from datetime import datetime
from .date_converter import convert_date

class ReportWriter:

    def __init__(self, template_path, output_path):
        self.output_path = Path(output_path)

        self.workbook = load_workbook(template_path)
        self.worksheet = self.workbook.active

        self.statement_revenue = Decimal("0.00")
        self.statement_liability = Decimal("0.00")

        self.currency_format = '#,##0.00'

        self.grand_amount = Decimal("0.00")
        self.grand_revenue = Decimal("0.00")
        self.grand_liability = Decimal("0.00")

        # Map column headers to their Excel column numbers.
        self.headers = {
            cell.value: cell.column
            for cell in self.worksheet[1]
            if cell.value is not None
        }

        # First transaction row, assuming headers are in row 1.
        self.current_row = 2

        # Fill used to mark the end of each statement.
        self.statement_fill = PatternFill(
            fill_type="solid",
            fgColor="FFBFBFBF",
        )

        # Fill used to mark a statement whose allocations don't balance.
        self.discrepancy_fill = PatternFill(
            fill_type="solid",
            fgColor="FFFFFF00",
        )

    def write_payment(self, payment, statement_date, statement_id, allocation):
        """Write one payment transaction."""

        self.worksheet.cell(
            row=self.current_row,
            column=self.headers["Cert #"],
            value=payment[0],
        )

        self.worksheet.cell(
            row=self.current_row,
            column=self.headers["State/ District"],
            value= "District" if payment[2] in ("District Issued Certificate") else "State"
        )

        self.worksheet.cell(
            row=self.current_row,
            column=self.headers["Trans. Date"],
            value=convert_date(payment[1]),
        )

        self.worksheet.cell(
            row=self.current_row,
            column=self.headers["Post. Date"],
            value=convert_date(statement_date),
        )

        self.worksheet.cell(
            row=self.current_row,
            column=self.headers["Activity Name"],
            value=payment[2],
        )

        self.worksheet.cell(
            row=self.current_row,
            column=self.headers["Employee Name"],
            value=payment[3],
        )

        self.worksheet.cell(
            row=self.current_row,
            column=self.headers["Emp. #"],
            value=payment[4],
        )

        self.worksheet.cell(
            row=self.current_row,
            column=self.headers["Order Number"],
            value=payment[5],
        )

        self.worksheet.cell(
            row=self.current_row,
            column=self.headers["Statement ID"],
            value=statement_id,
        )

        self.worksheet.cell(
            row=self.current_row,
            column=self.headers["AMT"],
            value=payment[6],
        )

        revenue = allocation[0]
        self.worksheet.cell(
            row=self.current_row,
            column=self.headers["District (Revenue 4490)"],
            value=revenue,
        )

        liabilities = allocation[1]
        self.worksheet.cell(
            row=self.current_row,
            column=self.headers["State (Liability 2230)"],
            value=liabilities,
        )

        self.statement_revenue += Decimal(str(revenue))
        self.statement_liability += Decimal(str(liabilities))

        self.worksheet.cell(
            row=self.current_row,
            column=self.headers["Notes"],
            value=payment[7],
        )

        self.format_currency(self.current_row)

        self.current_row += 1

    def write_refund(self, refund, statement_date, statement_id, allocation):

        self.worksheet.cell(
            row=self.current_row,
            column=self.headers["Cert #"],
            value=refund[0],
        )
        
        self.worksheet.cell(
            row=self.current_row,
            column=self.headers["State/ District"],
            value= "District" if refund[2] in ("District Issued Certificate") else "State"
        )
        
        self.worksheet.cell(
            row=self.current_row,
            column=self.headers["Trans. Date"],
            value=convert_date(refund[1]),
        )
        
        self.worksheet.cell(
            row=self.current_row,
            column=self.headers["Post. Date"],
            value=convert_date(statement_date),
        )
        
        self.worksheet.cell(
            row=self.current_row,
            column=self.headers["Activity Name"],
            value=refund[2],
        )
        
        self.worksheet.cell(
            row=self.current_row,
            column=self.headers["Employee Name"],
            value=refund[3],
        )
        
        self.worksheet.cell(
            row=self.current_row,
            column=self.headers["Emp. #"],
            value=refund[4],
        )
        
        self.worksheet.cell(
            row=self.current_row,
            column=self.headers["Order Number"],
            value=refund[5],
        )

        self.worksheet.cell(
            row=self.current_row,
            column=self.headers["Statement ID"],
            value=statement_id,
        )

        self.worksheet.cell(
            row=self.current_row,
            column=self.headers["AMT"],
            value=(-1 * refund[6]),
        )

        revenue = allocation[0]
        self.worksheet.cell(
            row=self.current_row,
            column=self.headers["District (Revenue 4490)"],
            value=revenue,
        )

        liabilities = allocation[1]
        self.worksheet.cell(
            row=self.current_row,
            column=self.headers["State (Liability 2230)"],
            value=liabilities,
        )

        self.statement_revenue += Decimal(str(revenue))
        self.statement_liability += Decimal(str(liabilities))

        #ADD RETURNED PAYMENT FIELDS (2 only)
        self.worksheet.cell(
            row=self.current_row,
            column=self.headers["Returned"],
            value=convert_date(refund[7]),
        )

        self.worksheet.cell(
            row=self.current_row,
            column=self.headers["Reason (Refund)"],
            value=refund[8],
        )

        self.format_currency(self.current_row)

        for column_name in [
            "AMT",
            "District (Revenue 4490)",
        ]:
            cell = self.worksheet.cell(
                row=self.current_row,
                column=self.headers[column_name],
            )

            new_font = copy(cell.font)
            new_font.color = "FFFF0000"
            cell.font = new_font

        for column_name in [
            "State (Liability 2230)",
        ]:
            cell = self.worksheet.cell(
                row=self.current_row,
                column=self.headers[column_name],
            )

            if liabilities != 0:
                new_font = copy(cell.font)
                new_font.color = "FFFF0000"
                cell.font = new_font
        

        self.current_row += 1

    def write_fee(self, fee):

        # Highlight the entire row
        for column in range(1, self.worksheet.max_column + 1):
            self.worksheet.cell(
                row=self.current_row,
                column=column,
            ).fill = self.statement_fill

        self.worksheet.cell(
            row=self.current_row,
            column=self.headers["Activity Name"],
            value="Statememt Fee",
        )

        self.worksheet.cell(
            row=self.current_row,
            column=self.headers["AMT"],
            value=fee,
        )

        self.worksheet.cell(
            row=self.current_row,
            column=self.headers["District (Revenue 4490)"],
            value=fee,
        )

        for column_name in [
            "AMT",
            "District (Revenue 4490)",
        ]:
            cell = self.worksheet.cell(
                row=self.current_row,
                column=self.headers[column_name],
            )
        
            new_font = copy(cell.font)
            new_font.color = "FFFF0000"
            cell.font = new_font

        self.current_row += 1

    def write_statement_total(self, statement_total, allocation_total, discrepancy=None):
        """Write statement totals and highlight the ending row.

        If discrepancy is given, the row is highlighted yellow and the
        difference is written to Notes.
        """

        row_fill = self.statement_fill if discrepancy is None else self.discrepancy_fill

        # Highlight the entire row
        for column in range(1, self.worksheet.max_column + 1):
            self.worksheet.cell(
                row=self.current_row,
                column=column,
            ).fill = row_fill

        if discrepancy is not None:
            self.worksheet.cell(
                row=self.current_row,
                column=self.headers["Notes"],
                value=f"OUT OF BALANCE: {discrepancy}",
            )

        # Statement ID label
        self.worksheet.cell(
            row=self.current_row,
            column=self.headers["Statement ID"],
            value="Total =",
        )

        # Financial totals
        self.worksheet.cell(
            row=self.current_row,
            column=self.headers["AMT"],
            value=statement_total,
        )

        total_revenue = allocation_total[0]
        self.worksheet.cell(
            row=self.current_row,
            column=self.headers["District (Revenue 4490)"],
            value=total_revenue,
        )

        total_liabilities = allocation_total[1]
        self.worksheet.cell(
            row=self.current_row,
            column=self.headers["State (Liability 2230)"],
            value=total_liabilities,
        )

        self.format_currency(self.current_row)

        # Add to grand totals
        self.grand_amount += Decimal(str(statement_total))
        self.grand_revenue += total_revenue
        self.grand_liability += total_liabilities

        for cell in self.worksheet[self.current_row]:
            new_font = copy(cell.font)
            new_font.bold = True
            cell.font = new_font

        self.current_row += 1

    def format_currency(self, row):
        columns = [
            self.headers["AMT"],
            self.headers["District (Revenue 4490)"],
            self.headers["State (Liability 2230)"],
        ]

        for column in columns:
            self.worksheet.cell(
                row=row,
                column=column,
            ).number_format = self.currency_format

    def write_grand_total(self):
        """Write the final totals across all statements."""

        for column in range(1, self.worksheet.max_column + 1):
            self.worksheet.cell(
                row=self.current_row,
                column=column,
            ).fill = self.statement_fill

        self.worksheet.cell(
            row=self.current_row,
            column=self.headers["Statement ID"],
            value="Grand Total =",
        )

        self.worksheet.cell(
            row=self.current_row,
            column=self.headers["AMT"],
            value=self.grand_amount,
        )

        self.worksheet.cell(
            row=self.current_row,
            column=self.headers["District (Revenue 4490)"],
            value=self.grand_revenue,
        )

        self.worksheet.cell(
            row=self.current_row,
            column=self.headers["State (Liability 2230)"],
            value=self.grand_liability,
        )

        self.format_currency(self.current_row)

        for cell in self.worksheet[self.current_row]:
            new_font = copy(cell.font)
            new_font.bold = True
            cell.font = new_font

        self.current_row += 1

    def apply_all_borders(self):

        thin_border = Side(
            style="thin",
            color="FF000000",
        )

        all_borders = Border(
            left=thin_border,
            right=thin_border,
            top=thin_border,
            bottom=thin_border,
        )

        for row in self.worksheet.iter_rows(
            min_row=1,
            max_row=self.worksheet.max_row,
            min_col=1,
            max_col=self.worksheet.max_column,
        ):
            for cell in row:
                cell.border = all_borders

    def format_header_footer(self, report_start_date, report_end_date, report_month):

        # Middle header: Report title and date range
        self.worksheet.oddHeader.center.text = (
            "OSP Monthly Transactions\n"
            f"Covering {report_start_date} - {report_end_date}"
        )

        # Right header: Current month and year
        self.worksheet.oddHeader.right.text = report_month

        # Right footer: Report production date
        self.worksheet.oddFooter.right.text = (
            f"Updated {datetime.now():%m/%d/%Y}"
        )

    def save(self):
        self.apply_all_borders()
        self.workbook.save(self.output_path)
        print(f"File saved to: {self.output_path}")
