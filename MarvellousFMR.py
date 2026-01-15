

def filterX(Task ,Element):
    Result = list()
    
    for no in Element:
        Ret = Task(no)
        if(Ret == True):
            Result.append(no)
    return Result
       
def MapX(Task,Element):
    Result = list()
    
    for no in Element:
        Ret = Task(no)
        Result.append(Ret)          
    return Result
   
def reduceX(Task,Element):
    sum = 0
    
    for no in Element:
        sum = Task(sum,no)
    return sum
