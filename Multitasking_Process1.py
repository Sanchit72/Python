import multiprocessing
import time
import os

def SumEven(No):
    print("PID OF SumEven:", os.getpid())        #51
    print("PPID OF SumEven:", os.getppid())      #21
    sum = 0
    for i in range(2,No+1,2):
        sum = sum + i
    print("Even sum is: ",sum)
    
def SumOdd(No):
    print("PID OF SumOdd:", os.getpid())         #101
    print("PPID OF SumOdd:", os.getppid())       #21
    sum = 0
    for i in range(1,No+1,2):
        sum = sum + i
    print("odd sum is: ",sum)
 
def main():
    print("PID OF Main:", os.getpid())       #21
    print("PPID OF Main:", os.getppid())     #CMD 11
    
    start_time = time.time()
    
    t1 = multiprocessing.Process(target=SumEven, args=(100000000,))
    t2 = multiprocessing.Process(target=SumOdd, args=(100000000,))
    
    t1.start()
    t2.start()
    
    t1.join()
    t2.join()
    end_time = time.time()
    
    print("Time requird: ",end_time - start_time)
    
if __name__ == "__main__": 
    main()