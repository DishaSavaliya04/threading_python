import threading

def display():
    for i in range(5):
        print("hello student")

t1=threading.Timer(5,display)
t1.start()

for i in range(4):
    print("main thread")


