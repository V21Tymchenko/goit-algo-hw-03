import datetime

def get_days_from_today(date):
    try:
        date_obj = datetime.datetime.strptime(date, "%Y-%m-%d").date()
    except ValueError:
        return 'Please enter a valid date'
    
    today = datetime.datetime.today().date()
    delta = today - date_obj
    
    return delta.days

print(get_days_from_today("2026-05-11"))


     


