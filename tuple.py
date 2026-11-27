mytuple = (15, "welcome", 75.3, True)

print("Original Tuple:", mytuple)

while True:
    print("\n1. Display")
    print("2. Search")
    print("3. Length")
    print("4. Count")
    print("5. Index")
    print("6. Slice")
    print("7. Maximum")
    print("8. Minimum")
    print("9. Convert to List")
    print("10. Exit")

    choice = int(input("Enter your choice: "))

    match choice:

        case 1:
            print("Tuple:", mytuple)

        case 2:
            x = input("Enter value to search: ")

            if x.isdigit():
                x = int(x)

            if x in mytuple:
                print("Value found")
            else:
                print("Value not found")

        case 3:
            print("Length =", len(mytuple))

        case 4:
            x = input("Enter value: ")

            if x.isdigit():
                x = int(x)

            print("Count =", mytuple.count(x))

        case 5:
            x = input("Enter value: ")

            if x.isdigit():
                x = int(x)

            if x in mytuple:
                print("Index =", mytuple.index(x))
            else:
                print("Value not found")

        case 6:
            print("Sliced Tuple:", mytuple[1:4])

        case 7:
            numbers = (10, 20, 30, 40, 50)
            print("Maximum =", max(numbers))

        case 8:
            numbers = (10, 20, 30, 40, 50)
            print("Minimum =", min(numbers))

        case 9:
            mylist = list(mytuple)
            print("Converted List:", mylist)

        case 10:
            print("Program exited")
            break

        case _:
            print("Invalid choice")
