def Cube(No):
        Cube = No * No * No
        return Cube

def main():
    print("Enter number : ")
    Value = int(input())

    Ret = Cube(Value)

    print(Ret)

if __name__ == "__main__":
    main()