from threading import Thread

def  display():
    for i in range(4):
        print("hello")
def show():
    for i in range(3):
        print("welcom!")

t1=Thread(target=display)
t2=Thread(target=show)

t1.start()
t1.join()
t2.start()

for i in range(4):
    print("hello")