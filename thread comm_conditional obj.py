import threading
import time

def data():
    con.acquire()
    with open('data.txt','w') as file:
        days=['monday','tuesday','wednesday','thursday','friday','saturday','sunday']
        for day in days:
            temp=input(f"enter temperature for {day}:")
            file.write(temp+"\n")
    con.notify_all()
    con.release()

def max_temp():
    con.acquire()
    con.wait(timeout=0)
    with open('data.txt','r') as file:
       
        data=file.readlines()
        max=float(data[0].strip("\n"))
        for temp in data[1:]:
            temp=float(temp.strip("\n"))
            if temp>max:
                max=temp
        print("maximum temparature is:",max)
    con.release()
 
def avg_temp():
    con.acquire()
    con.wait(timeout=0)
    with open('data.txt','r') as file:
       
        data=file.readlines()
        sum=0
        for temp in data:
            temp=float(temp.strip(" \n"))   
            sum=sum+temp
        avg=sum/len(data)
        print("averge temparature for week:",avg)
        con.release()
 
con=threading.Condition()

t1=threading.Thread(target=data)
t2=threading.Thread(target=max_temp)
t3=threading.Thread(target=avg_temp)

t1.run()
t2.run()
t3.run()