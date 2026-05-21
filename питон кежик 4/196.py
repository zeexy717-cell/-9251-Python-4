import time
dt_str = '24/07/2015 16:1'
now = time.time()
dt_struct = time.strptime(dt_str, '%d/%m/%Y %H:%M')
dt_epoch = time.mktime(dt_struct)
res = now - dt_epoch

print(res)