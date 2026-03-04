from datetime import date

def isleapyear(year): #leap year checker
    '''Leap year checker'''
    if year % 400 == 0:
        return True
    elif year % 100 == 0:
        return False
    elif year % 4 == 0:
        return True
    else:
        return False
    

def days_in_month(year,month): #Checking nmber of days in a month
    '''This used to check the number of days in a month depending if its a leap year or not'''

    month_days = [31,28,31,30,31,30,31,31,30,31,30,31]   
    
    if month > 12 or month < 1:
        return "Invalid month"
    
    if isleapyear(year):
        month_days[1] = 29
        
        return f"{year} is a leap year,{month} has {month_days[month- 1]} in it"
    else:
        return month_days[month - 1]
    

def calculate_age(b_year,b_month,b_day,c_day,c_month,c_year):
    age = c_year - b_year
    if c_month < b_month or (c_month == b_month and c_day < b_day):
        age -= 1
    
    month = c_month - b_month
    if month < 0:
        month += 12
        c_year-=1

    days = c_day - b_day
    if days < 0:
        month -= 1
        days += days_in_month(c_year, c_month - 1)
    
    
    return age ,month,days



b_year = int(input("What year were yo born: "))
b_month = int(input("What month were yo born: "))
b_day = int(input("What day were yo born: "))

today = date.today()
c_year = today.year
c_month = today.month
c_day = today.day

result = calculate_age(b_year,b_month,b_day,c_day,c_month,c_year)

print(f"Your age is {result[0]} years, {result[1]} months and {result[2]} days")