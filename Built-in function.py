from threading import Thread,main_thread,active_count,enumerate

def  display():
    print("main thread:",main_thread())
    for i in range(4):
        print("hello")
def show():
    for i in range(3):
        print("welcom!")

t1=Thread(target=display)
t2=Thread(target=show)

print(t1.is_alive())
t1.start()
print("number of thread",enumerate())
print(t1.is_alive())
