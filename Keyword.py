
def EmployeeInfo(Name,Age,Salary,City):
    print("Name :",Name)
    print("Age :",Age)
    print("Salary :",Salary)
    print("City :",City)
    
def main():
    # Positional
    #EmployeeInfo("Sanchit",21,2500.54,"Pune")      Correct
    #EmployeeInfo(21,"Sanchit","Pune",2500.54)      Wrong
    
    # Keyword
    EmployeeInfo(Age=26,Name="Sanchit",City="Pune",Salary=2500.54)  # Correct
  
if __name__ == "__main__":
    main()