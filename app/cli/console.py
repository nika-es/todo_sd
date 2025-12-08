from app.services.project_service import ProjectService
from app.services.task_service import TaskService


def run_cli():
    project_service = ProjectService()
    task_service = TaskService()

    while True:
        print("\n=== TO-DO LIST ===")
        print("1. Create Project")
        print("2. List Projects")
        print("3. Delete Project")
        print("4. Manage Tasks")
        print("0. Exit")
        choice = input("Choose: ")

        if choice == "1":
            name = input("Project name: ")
            desc = input("Description: ")
            print(project_service.create_project(name, desc))

        elif choice == "2":
            for p in project_service.list_projects():
                print(p)

        elif choice == "3":
            pid = int(input("Project ID: "))
            project_service.delete_project(pid)
            print("Deleted.")

        elif choice == "4":
            pid = int(input("Project ID: "))
            manage_tasks(pid, task_service)

        elif choice == "0":
            break


def manage_tasks(project_id: int, task_service: TaskService):
    while True:
        print("\n--- TASKS ---")
        print("1. Add Task")
        print("2. List Tasks")
        print("3. Edit Task")
        print("4. Delete Task")
        print("5. Change Status")
        print("0. Back")

        choice = input("Choose: ")

        if choice == "1":
            title = input("Task title: ")
            desc = input("Description: ")
            deadline = input("Deadline YYYY-MM-DD (optional): ").strip() or None
            print(task_service.add_task(project_id, title, desc, deadline))

        elif choice == "2":
            for t in task_service.list_tasks(project_id):
                print(t)

        elif choice == "3":
            tid = int(input("Task ID: "))
            new_title = input("New title: ") or None
            new_desc = input("New description: ") or None
            new_deadline = input("New deadline YYYY-MM-DD: ") or None
            new_status = input("New status: ") or None

            updates = {k: v for k, v in {
                "title": new_title,
                "description": new_desc,
                "deadline": new_deadline,
                "status": new_status
            }.items() if v}

            print(task_service.edit_task(tid, **updates))

        elif choice == "4":
            tid = int(input("Task ID: "))
            task_service.delete_task(tid)
            print("Deleted.")

        elif choice == "5":
            tid = int(input("Task ID: "))
            new_status = input("Status (todo/doing/done): ")
            print(task_service.change_status(tid, new_status))

        elif choice == "0":
            return
