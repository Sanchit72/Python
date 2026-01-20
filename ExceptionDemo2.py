
def main():
    try:
        print("Inside Try")
        Ans = 0
        print("Enter First Number: ")
        No = int(input())
        print("Enter Second Number: ")
        No2 = int(input())
    
    
        Ans = No / No2
        
    except:
        print("Inside Except")
    
    finally:
        print("Inside Finally")
        
    print("Division is: ",Ans)
    
if __name__ == "__main__":
    main()
    