Value1 = [10,20,30,40,10]   #list - Duplicate 
print(Value1[0])
Value1[2] = 35
print(Value1[2])

Value2 = (10,20,30,40,10)   #tuple - Duplicate 
print(Value2[0])
Value2[2] = 35
#print(Value2[2])    #Error

Value3 = {10,20,30,40,10}   #set - No Duplicate 
#print(Value3[0])   #Error