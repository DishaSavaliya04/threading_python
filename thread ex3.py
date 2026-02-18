from threading import Thread

#method
class student:
    @classmethod
    def display(n):
        for i in range(n):
            print("hello student")

s1=student()
t1=Thread(target=student.display,args=(4,))
t1.start()

for i in range(4):
    print("welcome..")