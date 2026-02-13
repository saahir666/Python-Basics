year = int(input("Enter a year to check it it is a leap year:"))
if (year <100 and year >0 ):
    if (year % 4 == 0):
        print(year, "is a leap year.")
    else:
        print(year, "is not a leap year.")

if (year <1000 and year >99):
    if (year % 40 == 0):
        print(year, "is a leap year.")
    else:
        print(year, "is not a leap year.")

if (year <10000 and year >999):
    if (year % 400 == 0):
        print(year, "is a leap year.")
    else:
        print(year, "is not a leap year.")

