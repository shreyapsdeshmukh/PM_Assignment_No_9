def Square(No):
        Square = No * No
        return Square

def main():
    print("Enter number : ")
    Value = int(input())

    Ret = Square(Value)

    print(Ret)

if __name__ == "__main__":
    main()