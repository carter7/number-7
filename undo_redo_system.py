
from node import Node

class Stack:
    def __init__(self):
        self.top = None

    def push(self, value):
        new_node = Node(value)
        new_node.next = self.top
        self.top = new_node

    def pop(self):
        if self.top is None:
            return None
        popped_value = self.top.value
        self.top = self.top.next
        return popped_value

    def peek(self):
        return self.top.value if self.top else None

    def is_empty(self):
        return self.top is None

    def print_stack(self):
        current = self.top
        values = []
        while current:
            values.append(str(current.value))
            current = current.next
        print(" -> ".join(values) if values else "[empty]")


def menu():
    undo_stack = Stack()
    redo_stack = Stack()

    while True:
        print("\n--- Undo/Redo System ---")
        print("1. Perform action")
        print("2. Undo")
        print("3. Redo")
        print("4. Show undo stack")
        print("5. Show redo stack")
        print("6. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            action = input("Enter action to perform: ")
            undo_stack.push(action)
            redo_stack = Stack()  # Clear redo stack
            print(f"Performed: {action}")

        elif choice == "2":
            action = undo_stack.pop()
            if action:
                redo_stack.push(action)
                print(f"Undid: {action}")
            else:
                print("Nothing to undo.")

        elif choice == "3":
            action = redo_stack.pop()
            if action:
                undo_stack.push(action)
                print(f"Redid: {action}")
            else:
                print("Nothing to redo.")

        elif choice == "4":
            print("Undo Stack:")
            undo_stack.print_stack()

        elif choice == "5":
            print("Redo Stack:")
            redo_stack.print_stack()

        elif choice == "6":
            print("Exiting...")
            break
        else:
            print("Invalid choice, try again.")


if __name__ == "__main__":
    menu()
