from pathlib import Path

REPORT_BASE_DIR = Path(r"T:\DEPOSITS")

### This method checks if a given report has a corresponding directory for its given month, and creates it if not
### Also checks if there are existing reports for the given month we're trying to generate, and prompts confirmation to overwrite if so
def report_folder_checker(month_half,  year_half, file_name):

    return


###Determines the school year based on the reconciliation month.
###July through December belong to the current year.
###January through June belong to the previous year.
def get_report_directory_school_year(reconcilaition_id):

    months_of_year = (
        "JUL",
        "AUG",
        "SEP",
        "OCT",
        "NOV",
        "DEC"
    )

    year = int(reconcilaition_id[3:])
    month = reconcilaition_id[:3]

    print(f"Report year half: {year}")

    if month in months_of_year:
        school_year = year
    else:
        school_year = year - 1

    school_year_string = f"{str(school_year)[-2:]}-{str(school_year + 1)[-2:]}"
    print(f"School year string for directory: {school_year_string}")

    return school_year_string

###creates the file names for our reports
###to be used with directory to create output path
def get_report_file_name(reconciliation_id):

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

    month = reconciliation_id[:3]
    year = reconciliation_id[3:]

    
    return