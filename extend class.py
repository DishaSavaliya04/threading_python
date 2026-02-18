from threading import Thread
from time import sleep

video=['threading','oop concept','file haandling','numpy']

class student(Thread):
    def __init__(self,val):
        print("constructor clled")
        self.kid=val
        Thread.__init__(self)
    def compression(self):
        print("compression video..")

    def run(self):
        a=10
        b=20
        self.compression()
        if self.kid:
            print("suitable for kids")
        for v in video:
            print(f"{v} start upploding")
            sleep(3)
            print(f"{v}video upploded")
        self.temp=a+b
s1=student(True)
s1.start()
sleep(5)
print("result:",s1.temp)

for i in range(4):
    sleep(0.5)
    print("copyright")