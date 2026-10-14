import time
from reader import read_acceleration

duration = 10
count = 0
start = time.perf_counter()

print("Testing MPU6050 sampling rate for 10 seconds...")

while time.perf_counter() - start < duration:
    read_acceleration()
    count += 1

elapsed = time.perf_counter() - start

print("Test completed")
print("Total readings:", count)
print("Elapsed time:", round(elapsed, 2), "seconds")
print("Average readings per second:", round(count / elapsed, 2))
