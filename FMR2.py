def CheckEven(No):
    return (No % 2 ==0)

def Increment(No):
    return No+1


def main():
    Data = [11,10,15,20,22,27,30]
    print("Actual Data is :",Data)
    
    FData = list(filter(CheckEven, Data))
    print("Data After Filter is :",FData)
    
    Mdata = list(map(Increment , FData))
    print("Data After Mapping is :",Mdata)
    
    
if __name__ == "__main__":
    main()