import time

#non default args should follow default args

def count(end, start=0):
    for x in range(start, end+1):
        print(x)
        time.sleep(1)

count(5)
