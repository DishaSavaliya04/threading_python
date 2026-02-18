from threading import Thread

def display(n,msg):
    for i in range(n):
        print(msg)

t1=Thread(target=display,args=(4,"hello student "))
t1.start()    
