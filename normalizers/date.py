from dateutil import parser


def normalize_date(date_string):
    """
    Convert dates to YYYY-MM format.
    """

    try:
        date = parser.parse(date_string)
        return date.strftime("%Y-%m")

    except:
        return None