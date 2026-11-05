def is_leap(year):
    return (year % 4 == 0 and year % 100 != 0) or year % 400 == 0 
def days_in_month( month, year):
    if month < 1 or month > 12 :
        return None
    if month == 2:
        return 29 if is_leap(year) else 28
    if month in (4, 6, 9, 11):
        return 30
    else :
        return 31
print()
for y in [1900, 2000, 2024, 2026]:
   print(y, "leap" if is_leap(y) else "not Leap")
   print("Feb 2024:", days_in_month(2, 2024),"| Feb 2026:", days_in_month(2,2026),"Apr:", days_in_month(4, 2026),"|month 13:", days_in_month(13,2026))

Leap_count = 0
for y in range(2000, 2025):
    if is_leap(y):
        Leap_count +=1
print("Leap years between 2000 and 2024:", Leap_count)        

