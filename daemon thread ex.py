from threading import *

def display():
    print("daemon thread..")

t1=Thread(target=display)
print("daemon thread nature:",t1.daemon)

t1.daemon=True
print("daemon thread nature after change:",t1.daemon)
t1.start()