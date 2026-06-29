days = input("Enter day: ").strip().lower()
attendees = int(input("Enter attendees: "))

weekdays = ["monday", "tuesday", "wednesday", "thursday", "friday"]
weekends = ["saturday", "sunday"]

def classifySuccessOfParty(day, attendees):
    if day not in weekdays and day not in weekends:
        return "Invalid day"

    if attendees < 0:
        return "Invalid attendees"

    if day in weekdays:
        if 700 <= attendees <= 1000:
            return "successful"
        else:
            return "unsuccessful"

    if day in weekends:
        if attendees >= 1500:
            return "successful"
        else:
            return "unsuccessful"

print(classifySuccessOfParty(days, attendees))