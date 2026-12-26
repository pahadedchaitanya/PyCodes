def timeConversion(s):
    # Extract the period (AM/PM)
    period = s[-2:]

    hour = int(s[:2])
    minute = s[3:5]
    second = s[6:8]

    if period == 'AM':
        if hour == 12:
            hour = 0
    else:
        if hour != 12:
            hour += 12

    return f"{hour:02d}:{minute}:{second}"