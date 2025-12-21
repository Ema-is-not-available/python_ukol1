from datetime import datetime, timedelta #datetime je součástí pythonu, nemusím ho instalovat

print(datetime.now())

apollo_start = datetime(1969, 7, 16, 14, 32)
print(apollo_start)
print(apollo_start.weekday())
print(apollo_start.isoweekday())