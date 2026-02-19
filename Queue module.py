from threading import Thread
from time import sleep
from queue import Queue

def producer(queue):
    print("producer: running")
    n=int(input("enter a number of student: "))
    for i in range(n):
        marks=float(input("enter marks:"))
        queue.put(marks)
    queue.put(None)
    print("producer: ending")

def consumer(queue):
    print("consumer running")
    while True:
        item=queue.get()
        if item is None:
            break
        print(f"got{item}:")

    print("consumer: ending")

queue=Queue()
t1=Thread(target=producer,args=(queue,))
t2=Thread(target=consumer,args=(queue,))

t1.start()
t2.start()

