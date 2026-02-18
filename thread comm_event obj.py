import threading
from time import sleep

e=threading.Event()

def light():
    while True:
        print("green light")
        e.set()
        sleep(2)
        
        print("red light")
        e.clear()
        sleep(5)
        e.set()

def traffic_msg():
    e.wait()
    while e.is_set():
        print("you can go..")
        sleep(0.5)
        e.wait()

t1=threading.Thread(target=light)
t2=threading.Thread(target=traffic_msg)

t1.start()
t2.start()
