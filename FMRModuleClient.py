# Using lambda function and  use own filterX , MapX , reduceX
from MarvellousFMR import filterX,MapX,reduceX

CheckEven = lambda No: (No % 2 ==0)
Increment = lambda No: No + 1
Add = lambda No1,No2: No1 + No2

def main():
    Data = [11,10,15,20,22,27,30]
    print("Actual Data is :",Data)
    
    FData = list(filterX(CheckEven, Data))
    print("Data After Filter is :",FData)
    
    MData = list(MapX(Increment , FData))
    print("Data After Mapping is :",MData)
    
    RData = reduceX(Add , MData)
    print("Data After Reduce is :",RData)
    
if __name__ == "__main__":
    main()