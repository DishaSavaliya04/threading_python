import threading 
import time

e=threading.Event()

def display():
    print("game is started..")
    time.sleep(2)
    e.set()

def end():
    e.wait()
    if e.is_set():
        print("game is over..")



t1=threading.Thread(target=display)
t2=threading.Thread(target=end)

t1.start()
t2.start()
