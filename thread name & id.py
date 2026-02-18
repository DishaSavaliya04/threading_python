from threading import Thread,current_thread
import os
def  display():
    for i in range(4):
        print("hello")
def show():
    for i in range(3):
        print("welcom!")

t1=Thread(target=display)
t2=Thread(target=show)
t1.name="disha"
print(t1.name)

t1.start()

print(t1.ident)
print(t1.native_id)
print(os.getpid())

current_thread().name ="mahi"
print(current_thread().name)