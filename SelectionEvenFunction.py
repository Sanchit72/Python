def CheckEven(No):
    if(No % 2 == 0):
        print("Number is Even")
    else:
        print("Number is Odd")

def main():
    
    CheckEven(21)       #Positional
    CheckEven(22)       #Keyword
if __name__ == "__main__":
    main()