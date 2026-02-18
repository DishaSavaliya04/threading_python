from threading import Thread,current_thread

def display(n,msg):
    print("current thread:",current_thread().name)
    for i in range(n):
        print(msg)

t1=Thread(target=display,kwargs={'n':4,'msg':"hello student"})
t1.start()

for i in range(4):
    print("welcome ")
