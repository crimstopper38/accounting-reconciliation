from datetime import datetime

def convert_date(date):
    converted_date = datetime.strptime(date, "%Y%m%d").strftime("%m/%d/%Y")
    return converted_date