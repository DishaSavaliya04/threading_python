from threading import *


mylock=Lock()

class bus:
    def __init__(self,name,available_seat,l):
        self.name=name
        self.available_seat=available_seat
        self.l=l
    def reserve(self,need_seat):
        self.l.acquire()
        print("Available seat are:",self.available_seat)
        if self.available_seat>=need_seat:
            nm=current_thread().name
            print(f"{need_seat} are allocated :{nm}")
            self.available_seat-=need_seat
        else:
            print("sorry not available seat")
        self.l.release()
      
b1=bus("pramukhraj travels",3,mylock)
t1=Thread(target=b1.reserve,args=(3,),name="disha")
t2=Thread(target=b1.reserve,args=(2,),name="priya")
t1.start()
t2.start()
    