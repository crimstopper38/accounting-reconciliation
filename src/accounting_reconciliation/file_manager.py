from pathlib import Path

# >>> PLACEHOLDER: set this to the folder that holds the monthly report folders. <<<
# Each month's reports go in a subfolder of this directory named "<Month> <Year>", e.g. "January 2027".
REPORT_BASE_DIR = Path(r"T:\DEPOSITS\PLACEHOLDER")

# Report types, used to build file names: "<Month> <Year> <type> (JD).xlsx"
OSP_REPORT_TYPE = "OSP Transactions"
OSMS_REPORT_TYPE = "OSMS Reconciliation"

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

###Turns a reconciliation ID (e.g. JAN2027) into its readable month and year (e.g. January 2027).
###Used for the report directory name, file names and report headings.
def get_report_month(reconciliation_id):

    month = months_dict[reconciliation_id[:3]]
    year = reconciliation_id[3:]

    return f"{month} {year}"

###Gets the directory the reports for a given month go into, creating it if it doesn't exist.
###The directory is REPORT_BASE_DIR / "<Month> <Year>", e.g. REPORT_BASE_DIR / "January 2027".
def get_report_directory(reconciliation_id):

    report_directory = REPORT_BASE_DIR / get_report_month(reconciliation_id)

    if report_directory.is_dir():
        print(f"Report directory found: {report_directory}")
    else:
        report_directory.mkdir(parents=True)
        print(f"Report directory created: {report_directory}")

    return report_directory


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
###report_type is OSP_REPORT_TYPE or OSMS_REPORT_TYPE
def get_report_file_name(reconciliation_id, report_type):

    file_name = f"{get_report_month(reconciliation_id)} {report_type} (JD).xlsx"
    print(f"{report_type} file name: {file_name}")

    return file_name
