from DataStructures.Stack import Stack

size = int(input("Enter the size of stack: "))
obj = Stack(size)

while True:
    print("\n1. Push Element")
    print("2. Pop Element")
    print("3. Peek Element")
    print("4. IsEmpty Stack")
    print("5. IsFull Stack")
    print("6. Delete Stack")
    print("7. Display Stack")
    print("8. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        if obj.isFull():
            print("Stack is full.")
        else:
            element = input("Enter the element to push: ")
            obj.push(element)
            print("Element pushed successfully.")

    elif choice == 2:
        if obj.isEmpty():
            print("Stack is empty.")
        else:
            print("Popped element:", obj.pop())

    elif choice == 3:
        if obj.isEmpty():
            print("Stack is empty.")
        else:
            print(f"Top element of Stack is {obj.peek()}")

    elif choice == 4:
        if obj.isEmpty():
            print("Stack is empty.")
        else:
            print("Stack is not empty.")

    elif choice == 5:
        if obj.isFull():
            print("Stack is full.")
        else:
            print("Stack is not full.")

    elif choice == 6:
        obj.mystack = None
        print("Stack deleted.")

    elif choice == 7:
        obj.display()

    elif choice == 8:
        break

    else:
        print("Invalid choice.")
