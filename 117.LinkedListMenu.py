from DataStructures.LinkedList import LinkedList

def main():

    ll = LinkedList()

    while True:

        print("\n1. Insert at Front")
        print("2. Insert at End")
        print("3. Insert by Index")
        print("4. Delete by Position")
        print("5. Delete by Value")
        print("6. Search")
        print("7. Get Length")
        print("8. Reverse")
        print("9. Print List")
        print("10. Get Element by Index")
        print("11. Get Index of Value")
        print("12. Exit")

        choice = int(input("Enter your choice: "))

        try:

            if choice == 1:
                data = int(input("Enter data: "))
                ll.insertFront(data)

            elif choice == 2:
                data = int(input("Enter data: "))
                ll.insert(data)

            elif choice == 3:
                pos = int(input("Enter index: "))
                data = int(input("Enter data: "))
                ll.insertByIndex(pos, data)

            elif choice == 4:
                pos = int(input("Enter position: "))
                ll.deleteByPosition(pos)

            elif choice == 5:
                data = int(input("Enter value: "))
                ll.deleteByValue(data)

            elif choice == 6:
                data = int(input("Enter value to search: "))
                pos = ll.search(data)
                print("Value found at index:", pos)

            elif choice == 7:
                print("Length:", ll.length())

            elif choice == 8:
                ll.reverse()
                print("Linked List reversed.")

            elif choice == 9:
                ll.printList()

            elif choice == 10:
                pos = int(input("Enter index: "))
                print("Element:", ll.get(pos))

            elif choice == 11:
                data = int(input("Enter value: "))
                print("Index:", ll.getIndex(data))

            elif choice == 12:
                break
                sys.close()

            else:
                print("Invalid choice.")

        except (IndexError, ValueError) as e:
            print("Warning:", e)
main()
