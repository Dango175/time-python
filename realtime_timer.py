import time

while True:
    lt = time.localtime()
    timer = time.strftime("%m.%d.%Y, %H:%M:%S", lt)
    print(f"\r{timer}", end="")
