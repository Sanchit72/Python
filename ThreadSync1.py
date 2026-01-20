import threading

icnt  = 0

def Update():
    global icnt
    
    for _ in range(2000000):
        icnt = icnt + 1
        
def main():
    global icnt
    
    Update()
    Update()
    
    print("Value of icnt is :",icnt)
if __name__ == "__main__":
    main()