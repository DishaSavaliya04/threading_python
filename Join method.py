from threading import Thread
from time import sleep
def upload():
    print("uploading start")
    sleep(2)
    print("video uploading ")

def notification():
    print("send notification")

t1=Thread(target=upload)
t2=Thread(target=notification)

t1.start()
t1.join()
t2.start()

for i in range(4):
    print("hello")
