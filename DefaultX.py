
def EmployeeInfo(Name,Age,Salary,City="Mumbai"):
    print("Name :",Name)
    print("Age :",Age)
    print("Salary :",Salary)
    print("City :",City)
    
def main():
   
    
    EmployeeInfo("Sanchit",21,5045.43)         # Correct
    EmployeeInfo("Sanchit",21,5045.43,"Pune")  # Correct
  
if __name__ == "__main__":
    main()