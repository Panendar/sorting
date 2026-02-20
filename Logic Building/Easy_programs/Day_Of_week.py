# Month codes are calculated using (total days before that month % 7).
# Since a week has 7 days, we only care about remainder when divided by 7.
# These values are precomputed for a normal year to simplify day calculation.
# In leap years, January and February shift by 1 because February has 29 days.

# Month codes = (total days before that month) % 7.
# We use mod 7 because weekdays repeat every 7 days.
# Leap year shifts Jan/Feb by 1 due to February having 29 days.

# Step 1: Calculate the Month Code: Each month has a predefined month code, and the value for each month is as follows:
# January = 6, February = 2 (1 for leap years), March = 2, April = 5, May = 0, June = 3, July = 5, August = 1, September = 4, October = 6, November = 2, December = 4
# Step 2: Calculate the Year Code: The year code is calculated based on the last two digits of the year. The steps are:
# Take the last two digits of the year. For 1995, the last two digits are 95.
# Multiply by 1.25: 95×1.25=118.75
# Take the floor of the result (i.e., the greatest integer less than or equal to the result)
# Apply modulo 7: 118%7=5
# If the year is a multiple of 400, use the last two digits as they are without any changes.
# Step 3: Apply Century Adjustment: Adjust for the century of the year:
# For years between 100 and 199: Add 5.
# For years between 200 and 299: Add 3.
# For years between 300 and 399: Add 1.
# This step is used to account for the shifting of days due to century years (e.g., 1800, 1900).
# Step 4: Calculate the Day of the Week
# Now that we have the date, month code, and year code, we simply sum them and take the result modulo 7 to determine the day of the week:


def day_of_week(d, m, y):
    month_code = [6, 2, 2, 5, 0, 3, 5, 1, 4, 6, 2, 4]

    if m < 3:
        y -= 1  
    year_code = (y % 100) + (y % 100) // 4
    year_code = (year_code + (y // 100) // 4 + 5 * (y // 100)) % 7
    return (d + month_code[m - 1] + year_code) % 7

day = 15
month = 6
year = 1995

day_of_week_result = day_of_week(day, month, year)

print(day_of_week_result)           # 0->sunday, 1-> monday, ...