def DivisibleBy(No):
        if(No % 3 == 0 and No % 5 == 0):
             return True
        else:
             return False

def main():
    print("Enter number : ")
    Value = int(input())

    Ret = DivisibleBy(Value)

    if(Ret == True):
        print("Divisible by 3 and 5")

if __name__ == "__main__":
    main()