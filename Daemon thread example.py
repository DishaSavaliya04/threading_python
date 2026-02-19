from threading import *
from time import sleep

def display():
    for i in range(5):
        print("teaching session",i)
        sleep(0.5)
        
t1=Thread(target=display)
t1.daemon=True
t1.start()

sleep(2)
print("exam start..")
print("exam over..")