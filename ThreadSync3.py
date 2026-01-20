import threading

icnt  = 0
lobj = threading.Lock()

def Update():
    global icnt
    
    for _ in range(2000000):
        with lobj:
            icnt = icnt + 1
        
def main():
    global icnt
    
    t1 = threading.Thread(target=Update)
    t2 = threading.Thread(target=Update)
    
    t1.start()
    t2.start()
    
    t1.join()
    t2.join()
    
    print("Value of icnt is :",icnt)
if __name__ == "__main__":
    main()