# Селезнев Александр | РПО 25/2
import platform,time,statistics

def compute(n):
    return sum(i*i for i in range(n))

print(platform.machine(),platform.system(),platform.python_version())
compute(10000)
for n in (100000,500000,1000000):
    times=[]
    for _ in range(7):
        start=time.perf_counter_ns()
        value=compute(n)
        times.append((time.perf_counter_ns()-start)/1e6)
        assert value==n*(n-1)*(2*n-1)//6
    print(n, 'мс',times,'медиана',statistics.median(times),'млн итераций/с',n/statistics.median(times)/1000)
