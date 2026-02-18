from threading import Thread
import time
from time import sleep
def square(num):
    print("finding square")
    time.sleep(2)
    print(f" square of{num}:",num**2)

def cube(num):
    print("finding cube")
    time.sleep(2)
    print(f" cube of{num}:",num**3)

t1=Thread(target=square,args=(3,))
t2=Thread(target=cube,args=(3,))

t1.start()
t2.start()
t1.join()
t1.join()


