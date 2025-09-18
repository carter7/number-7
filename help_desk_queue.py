

from node import Node

class Queue:
    def __init__(self):
        self.front = None
        self.rear = None

    def enqueue(self, value):
        new_node = Node(value)
        if self.rear:
            self.rear.next = new_node
        self.rear = new_node
        if self.front is None:
            self.front = new_node

    def dequeue(self):
        if self.front is None:
            return None
        removed_value = self.front.value
        self.front = self.front.next
        if self.front is None:
            self.rear = None
        return removed_value

    def peek(self):
        return self.front.value if self.front else None

    def is_empty(self):
        return self.front is None

    def print_queue(self):
        current = self.front
        values = []
        while current:
            values.append(str(current.value))
            current = current.next
        print(" <- ".join(values) if values else "[empty]")


def menu():
    queue = Queue()

    while True:
        print("\n--- Help Desk Ticket System ---")
        print("1. Add customer")
        print("2. Help next customer")
        print("3. Peek next customer")
        print("4. Show all customers")
        print("5. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            name = input("Enter customer name: ")
            queue.enqueue(name)
            print(f"Added {name} to the queue.")

        elif choice == "2":
            customer = queue.dequeue()
            if customer:
                print(f"Helping customer: {customer}")
            else:
                print("No customers in queue.")

        elif choice == "3":
            customer = queue.peek()
            if customer:
                print(f"Next customer: {customer}")
            else:
                print("Queue is empty.")

        elif choice == "4":
            print("Current queue:")
            queue.print_queue()

        elif choice == "5":
            print("Exiting...")
            break
        else:
            print("Invalid choice, try again.")


if __name__ == "__main__":
    menu()

