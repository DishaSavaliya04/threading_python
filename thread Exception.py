import threading 
from time import sleep

def hook(args):
    print("exception occured")
    print(args[0])
    print(args[1])
    print(args[2])
    print(args[3])

def display():
    for i in range(3):
        print("hello"+1)
        sleep(1)
def show():
    for i in range(4):
        print("welcome")
        sleep(0.5)

threading.excepthook=hook
t1=threading.Thread(target=display)
t2=threading.Thread(target=show)

t1.start()
t2.start()
t1.join()
t2.join()
for i in range(3):
    print("student")

