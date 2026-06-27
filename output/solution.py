class Stack:
    def __init__(self):
        self.stack = []

    def push(self, item):
        self.stack.append(item)
        print(f"Element {item} pushed onto stack.")

    def pop(self):
        if not self.stack:
            return "Stack is empty"
        return f"Element {self.stack.pop()} popped from stack."

    def display(self):
        if not self.stack:
            return "Stack is empty"
        return f"Stack elements: {self.stack}"

def main():
    stack = Stack()
    while True:
        print("\nMenu:")
        print("1. Push")
        print("2. Pop")
        print("3. Display")
        print("4. Exit")
        choice = input("Enter your choice: ")

        if choice == '1':
            item = input("Enter the element to push: ")
            stack.push(item)
        elif choice == '2':
            print(stack.pop())
        elif choice == '3':
            print(stack.display())
        elif choice == '4':
            print("Exiting program...")
            break
        else:
            print("Invalid choice! Please enter again.")

if __name__ == "__main__":
    main()