No = 21         #Global

def Fun():
    global No    
    print("Value of No from fun is :",No)       #21
    No = No + 1
    print("Value of No from fun is :",No)       #22

print("Value of No is :",No)        #21
Fun()
print("Value of No is :",No)        #22