#checking code

def display_menu():
    print("\n To Do List Menu")
    print("1. View all tasks")
    print("2. Add a new task")
    print("3. Remove a task")
    print("4. Exit")
    print("---------------")



def view_tasks(task_lists):
    if not task_lists:
        print("Your To Do List is empty")
    else:
        for i, task in enumerate(task_lists, 1):
            print(f"{i}. {task}")




def main():
    display_menu()
    # single source of truth: data
    tasks = ["Buy shampoo", "Wash car", "Take bins out"]
    choice = input("Enter your choice: ")

    if choice == '1':
        view_tasks(tasks)



main()