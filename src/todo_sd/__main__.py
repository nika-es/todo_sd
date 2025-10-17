from src.services.project_service import ToDoList

def main():
    todo = ToDoList()

    while True:
        print("\n--- TO-DO LIST ---")
        print("1. Create Project")
        print("2. List Projects")
        print("3. Delete Project")
        print("0. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            name = input("Project name: ")
            desc = input("Project description: ")
            try:
                project = todo.create_project(name, desc)
                print("✅ Project created:", project)
            except Exception as e:
                print("❌", e)

        elif choice == "2":
            for p in todo.list_projects():
                print(p)

        elif choice == "3":
            pid = int(input("Project ID to delete: "))
            try:
                todo.delete_project(pid)
                print("🗑️ Deleted.")
            except Exception as e:
                print("❌", e)

        elif choice == "0":
            break

if __name__ == "__main__":
    main()