from pathlib import Path
from openpyxl import load_workbook
from decimal import Decimal
from datetime import datetime
from .date_converter import convert_date

class OsmsReportWriter:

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

        self.current_row = 2

    def write_report_heading(self, report_start_date, report_end_date, report_month):

        report_month_text = f"MONTHLY RECONCILIATION/OSMS {report_month}"

        self.worksheet.cell(
            row=self.current_row,
            column= 1,
            value=report_month_text
        )

        self.current_row += 1

        report_date_range_text = f"OSMS STATEMENT DATE RANGE: {report_start_date} - {report_end_date}"

        self.worksheet.cell(
            row=self.current_row,
            column=1,
            value=report_date_range_text
        )

        self.current_row = 6

    def write_statement_info(self, statement, revenue_liabilities_totals):

        statement_start_date = convert_date(statement[2])
        statement_end_date = convert_date(statement[3])
        statement_date_range = f"{statement_start_date}-{statement_end_date}"
        statement_id = statement[1]
        statement_total = statement[5]
        statement_total_revenue = revenue_liabilities_totals[0]
        statement_total_liabilitis = revenue_liabilities_totals[1]

        self.worksheet.cell(
            row=self.current_row,
            column=2,
            value=statement_date_range,
        )

        self.worksheet.cell(
            row=self.current_row,
            column=4,
            value=statement_id,
        )

        self.worksheet.cell(
            row=self.current_row,
            column=6,
            value=statement_total,
        )

        self.worksheet.cell(
            row=self.current_row,
            column=10,
            value=statement_total_revenue,
        )

        self.worksheet.cell(
            row=self.current_row,
            column=12,
            value=statement_total_liabilitis,
        )

        self.current_row += 1

    def write_report_totals(self, report_total, revenue_total, liabilities_total):

        self.current_row = 34

        self.worksheet.cell(
            row=self.current_row,
            column=6,
            value=report_total,
        )

        self.worksheet.cell(
            row=self.current_row,
            column=10,
            value=revenue_total,
        )

        self.worksheet.cell(
            row=self.current_row,
            column=12,
            value=liabilities_total,
        )

        self.current_row += 1

        self.worksheet.cell(
            row=self.current_row,
            column=6,
            value=report_total,
        )
        
        self.worksheet.cell(
            row=self.current_row,
            column=10,
            value=revenue_total,
        )
        
        self.worksheet.cell(
            row=self.current_row,
            column=12,
            value=liabilities_total,
        )

    def write_generation_date(self):

        self.current_row = 54

        today = f"{datetime.now():%m/%d/%Y}"
        self.worksheet.cell(
            row=self.current_row,
            column=11,
            value=today,
        )

    def save(self):
        self.workbook.save(self.output_path)
        print(f"File saved to: {self.output_path}")