("welcome to the calculator program!")
print("====CALCULATOR====")
print("1.Add")
print("2.substract")
print("3.multiply")
print("4.divide")
print("5.exit")

while True:
 choice = int(input("choose an option: "))
 if choice == 5:
     print("goodbye")
     break
 num1 = float(input("pick your first number: "))
 num2 = float(input("pick your second number: "))
 
 if choice == 1:
    answer = num1 + num2
    print(answer)
 elif choice == 2:
    num1 - num2
    answer = num1 - num2
    print(answer)
 elif choice == 3:
    num1 * num2
    answer = num1 * num2
    print(answer)
 elif choice == 4:
    num1 / num2
    answer = num1 / num2
    print(answer)
 else:
     print("invalid")

