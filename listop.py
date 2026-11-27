mylist = [10, 20, "hi", 30]

print("Original List:", mylist)

while True:
    print("\n1. Append")
    print("2. Display")
    print("3. Insert")
    print("4. Pop")
    print("5. Reverse")
    print("6. Search")
    print("7. Length")
    print("8. Count")
    print("9. Index")
    print("10. Clear")
    print("11. Exit")

    choice = int(input("Enter your choice: "))

    match choice:

        case 1:
            x = input("Enter value: ")
            mylist.append(x)
            print("List:", mylist)

        case 2:
            print("List:", mylist)

        case 3:
            pos = int(input("Enter position: "))
            x = input("Enter value: ")
            mylist.insert(pos, x)
            print("List:", mylist)

        case 4:
            if mylist:
                print("Removed:", mylist.pop())
                print("List:", mylist)
            else:
                print("List is empty")

        case 5:
            mylist.reverse()
            print("Reversed List:", mylist)

        case 6:
            x = input("Enter value to search: ")

            if x.isdigit():
                x = int(x)

            if x in mylist:
                print("Value found")
            else:
                print("Value not found")

        case 7:
            print("Length =", len(mylist))

        case 8:
            x = input("Enter value: ")

            if x.isdigit():
                x = int(x)

            print("Count =", mylist.count(x))

        case 9:
            x = input("Enter value: ")

            if x.isdigit():
                x = int(x)

            if x in mylist:
                print("Index =", mylist.index(x))
            else:
                print("Value not found")

        case 10:
            mylist.clear()
            print("List cleared")

        case 11:
            print("Program exited")
            break

        case _:
            print("Invalid choice")
