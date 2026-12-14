import logging
from pathlib import Path
from .database import get_connection
from .report_builder import report_builder
from .validator import validate_rec_id

#PROJECT_ROOT = Path(__file__).resolve().parents[2]
#QUERY_PATH = PROJECT_ROOT / "get_gl_statements_with_statements.sql"

#sql_query = QUERY_PATH.read_text(encoding="utf-8")

logging.basicConfig(
    filename= Path(__file__).resolve().parent / "daily_update.log",
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
)

def main():

    print("Using the format [MMMYYYY], example: sep2026, oct2027")
    #user input for month we want to reconcile
    reconciliation_id = input("Enter report to produce: ").upper()

    #loop until input is right
    while not validate_rec_id(reconciliation_id):
        print("Invalid reconciliation ID. Must be in 'MMMYYYY' format. Please try again.")
        reconciliation_id = input("Enter report to produce: ").upper()

    #Calling report builder with user input month
    print("Calling report_builder.")
    report_builder(reconciliation_id)

if __name__ == "__main__":
    main()