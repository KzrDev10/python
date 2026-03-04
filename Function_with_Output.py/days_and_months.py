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



year = int(input("Enter a year: "))            
month = int(input("Enter a month: "))
days = days_in_month(year,month)

print(days)