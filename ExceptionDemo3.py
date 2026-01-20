
def main():
    try:
        print("Inside Try")
        Ans = 0
        print("Enter First Number: ")
        No = int(input())
        print("Enter Second Number: ")
        No2 = int(input())
    
        Ans = No / No2
        
    except ZeroDivisionError as zobj:
        print("Inside Except",zobj)
        
    except ValueError as vobj:
        print("Inside Except",vobj)
        
    except Exception as eobj:
        print("Inside Except",eobj)
    
    finally:
        print("Inside Finally")
        
    print("Division is: ",Ans)
    
if __name__ == "__main__":
    main()
    