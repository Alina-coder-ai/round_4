import time

n = int(input("Enter the number of seconds for the countdown: "))
for i in range(n, 0, -1):
    print(f"Time remaining: {i} seconds")
    time.sleep(1)
else:
    print("Time's up!")
    