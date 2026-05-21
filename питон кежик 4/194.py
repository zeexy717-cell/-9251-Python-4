import time
now = time.time()
utc_time = time.gmtime(now)
print(f"UTC: {utc_time.tm_hour}:{utc_time.tm_min}")
local_time = time.localtime(now)
print(f"Локальное: {local_time.tm_hour}:{local_time.tm_min}")
diff = local_time.tm_hour - utc_time.tm_hour
print(f"Разница с UTC: {diff} ч.")