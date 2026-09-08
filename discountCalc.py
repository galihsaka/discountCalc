while True:
    print("Welcome to discount calculator program")
    price=int(input("Input price: "))
    discount=int(input("Input discount(%): "))
    finalPrice=str((price-(price*(discount/100))))
    print("The Final price: Rp. "+finalPrice)
    print("Thank you")
    confirm=input("Do you want to use again? (y/n): ")
    if confirm.lower()=='n':
        break