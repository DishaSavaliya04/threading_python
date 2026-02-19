import threading
import time


barrier=threading.Barrier(4)
def player(name):
    print(f"{name} started..")
    score=5
    for i in range(5):
        time.sleep(2)
        print(f"{name} is playing..")

    barrier.wait()
    print(f"{name} scored {score}")

    print(f"wining amount to {name}")

thread=[]
players=['disha','pari','priya','mahi']
for name in players:
    t1=threading.Thread(target=player,args=(name,))
    thread.append(t1)
    t1.start()