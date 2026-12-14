from .query_loader import load_query
from .database import get_connection

gl_query = load_query("get_gl_statements_with_statements.sql")
payments_query = load_query("get_payments_with_dates.sql")
refund_query = load_query("get_refunds.sql")

#get statements
def get_statements(reconciliation_id):
    with get_connection() as conn:
        cursor = conn.cursor()
    
        # Query 1: Retrieve GL statements
        print("Executing GL query")
        cursor.execute(gl_query, reconciliation_id)
    
        print("Query executed")

        statements = cursor.fetchall()
    return statements

#get payments
def get_payments(start_date, end_date):
    with get_connection() as conn:
        cursor = conn.cursor()
    
        # Query 2: Retrieve payments
        print("Executing payments query")
        cursor.execute(payments_query, start_date, end_date)
    
        print("Query executed")

        payments = cursor.fetchall()
    return payments

#get refunds
def get_refunds(start_date, end_date):
    with get_connection() as conn:
        cursor = conn.cursor()
        
        # Query 3: Retrieve refunds
        print("Executing refunds query")
        cursor.execute(refund_query, start_date, end_date)
        
        print("Query executed")

        refunds = cursor.fetchall()
    return refunds