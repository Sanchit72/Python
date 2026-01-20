import threading

icnt  = 0

def Update():
    global icnt
    
    for _ in range(2000000):
        icnt += 1
        

if __name__ == "__main__":
    icnt = 0
    
    t1 = threading.Thread(target=Update)
    t2 = threading.Thread(target=Update)
    
    t1.start()
    t2.start()
    
    t1.join()
    t2.join()
    
    print("Value of icnt is :",icnt)