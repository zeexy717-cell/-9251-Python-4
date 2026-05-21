import time
dt1 = '12/02/23 10:12:54'
dt2 = '31/12/24 19:38:21'
fmt = '%d/%m/%y %H:%M:%S'
tm1 = time.mktime(time.strptime(dt1, fmt))
tm2 = time.mktime(time.strptime(dt2, fmt))
diff_seconds = tm2 - tm1
diff_days = diff_seconds / 86400

print(diff_days)