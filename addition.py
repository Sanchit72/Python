def Add(No1,No2):
    Ans = 0;
    Ans = No1 + No2
    return Ans
 
def main():
    value1= int(input("Enter First Number: "))
    value2 = int(input("Enter Second Number: "))
    result = 0
     
    result = Add(value1,value2)
    print("Addition is :",result)
main()
