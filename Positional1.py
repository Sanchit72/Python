
def Display(A,B,C,D):
    print(A,B,C,D)
    
def main():
  #  Display(10,20) Not Allowed -less argument
  # Display(10,20,30,40,50) Not Allowed -extra argument
  Display(10,20,30,40)  # allowed
if __name__ == "__main__":
    main()