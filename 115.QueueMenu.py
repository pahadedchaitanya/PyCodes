from DataStructures.Queue import Queue

size = int(input("Enter the size of queue: "))
obj = Queue(size)

while True:
    print("\n1. Enqueue Element")
    print("2. Dequeue Element")
    print("3. Peek Element")
    print("4. IsEmpty Queue")
    print("5. IsFull Queue")
    print("6. Size of Queue")
    print("7. Delete Queue")
    print("8. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        
        element = input("Enter the element to enqueue: ")
        obj.enqueue(element)

    elif choice == 2:
        print("Dequeued element:", obj.dequeue())

    elif choice == 3:
        print("Front element of Queue:", obj.peek())

    elif choice == 4:
        if obj.isEmpty():
            print("Queue is empty.")
        else:
            print("Queue is not empty.")
    elif choice == 5:
        if obj.isFull():
            print("Queue is Full")
        else:
            print("Queue is Not Full")

    elif choice == 6:
        print("Size of Queue:", obj.size())

    elif choice == 7:
        obj.delete()
        print("Queue deleted.")

    elif choice == 8:
        break
    else:
        print("Invalid choice.")
