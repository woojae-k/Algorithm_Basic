import datetime as dt
today = dt.datetime.now()
d = dt.timedelta(seconds=32400)

s=today+d

print(s.strftime("%Y-%m-%d"))
