from datetime import datetime

current_year = datetime.now().year

months_list = [
    "JAN",
    "FEB",
    "MAR",
    "APR",
    "MAY",
    "JUN",
    "JUL",
    "AUG",
    "SEP",
    "OCT",
    "NOV",
    "DEC"
]

def validate_rec_id(reconciliation_id):

    #first check, length
    if len(reconciliation_id) != 7:
        return False

    #second check once length established
    month_half = reconciliation_id[:3].upper()
    print(f"Month half of input: {month_half}")

    year_half = reconciliation_id[3:]
    print(f"Year half of input: {year_half}")

    #checking that month is a month in the year
    if month_half not in months_list:
        return False

    #checking that year is actually a year
    if not year_half.isdigit():
        return False
    
    #checking for valid year
    if int(year_half) > current_year:
        return False
    
    return True