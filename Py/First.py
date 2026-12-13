num1 = int(input(""))
num2 = int(input(""))
op = input("")

def gg(num1, num2, op):
    if op == "-":
        print(num1 - num2)
    elif op == "+":
        print(num1 + num2)
    else:
        print("Invalid operator")

def IsPrime(num):
    if num < 2:
        return False

    for i in range(2, num):
        if num % i == 0:
            return False

    return True


num = int(input(""))

if IsPrime(num):
    print("Prime")
else:
    print("Not Prime")


def Length(text):
    count = 0

    for char in text:
        count += 1

    return count


word = input("Enter a string: ")
print(Length(word))