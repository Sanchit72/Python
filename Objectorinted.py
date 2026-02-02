class Arithematic:
    def Addition(self,a,b):
        return a + b

    def Substraction(self,a,b):
        return a - b

No1 = 0
No2 = 0
Ans = 0

No1 = int(input("Enter First Number: "))
No2 = int(input("Enter Second Number: "))

Ans = Arithematic().Addition(No1,No2)
print("Addition is: ",Ans)

Ans = Arithematic().Substraction(No1,No2)
print("Substrction is: ",Ans)