import sys, os
from datetime import datetime
from todo_sd.services.project_service import ToDoList
from todo_sd.services.task_service import TaskService
from todo_sd.utils.exceptions import ValidationError, NotFoundError

# Ensure correct path for imports when running "python -m todo_sd"
sys.path.append(os.path.dirname(os.path.dirname(__file__)))


def manage_tasks(project):
    """CLI for managing tasks within a project."""
    task_service = TaskService(project)
    while True:
        print(f"\n--- Manage Tasks for Project: {project.name} ---")
        print("1. Add Task")
        print("2. List Tasks")
        print("3. Edit Task")
        print("4. Delete Task")
        print("5. Change Task Status")
        print("0. Back")

        choice = input("Choose an option: ")

        try:
            if choice == "1":
                title = input("Task title: ")
                desc = input("Task description: ")
                deadline = input("Deadline (YYYY-MM-DD, optional): ").strip() or None
                task = task_service.add_task(title, desc, "todo", deadline)
                print("✅ Task added:", task)

            elif choice == "2":
                tasks = task_service.list_tasks()
                if not tasks:
                    print("No tasks yet.")
                else:
                    for t in tasks:
                        print(t)

            elif choice == "3":
                tid = int(input("Task ID to edit: "))
                new_title = input("New title (or leave empty): ") or None
                new_desc = input("New description (or leave empty): ") or None
                new_deadline = input("New deadline (YYYY-MM-DD, optional): ").strip() or None
                new_status = input("New status (todo/doing/done or leave empty): ") or None

                updates = {}
                if new_title:
                    updates["title"] = new_title
                if new_desc:
                    updates["description"] = new_desc
                if new_deadline:
                    updates["deadline"] = datetime.strptime(new_deadline, "%Y-%m-%d")
                if new_status:
                    updates["status"] = new_status

                updated = task_service.edit_task(tid, **updates)
                print("✏️ Task updated:", updated)

            elif choice == "4":
                tid = int(input("Task ID to delete: "))
                task_service.delete_task(tid)
                print("🗑️ Task deleted.")

            elif choice == "5":
                tid = int(input("Task ID: "))
                new_status = input("New status (todo/doing/done): ")
                updated = task_service.change_status(tid, new_status)
                print("🔄 Status changed:", updated)

            elif choice == "0":
                break

        except ValidationError as e:
            print("⚠️ Validation error:", e)
        except NotFoundError as e:
            print("🚫 Not found:", e)
        except Exception as e:
            print("❌ Unexpected error:", e)


def main():
    """Main menu for managing projects."""
    todo = ToDoList()

    while True:
        print("\n--- TO-DO LIST ---")
        print("1. Create Project")
        print("2. List Projects")
        print("3. Delete Project")
        print("4. Manage Project Tasks")
        print("0. Exit")

        choice = input("Choose an option: ")

        try:
            if choice == "1":
                name = input("Project name: ")
                desc = input("Project description: ")
                project = todo.create_project(name, desc)
                print("✅ Project created:", project)

            elif choice == "2":
                projects = todo.list_projects()
                if not projects:
                    print("No projects found.")
                else:
                    for p in projects:
                        print(p)

            elif choice == "3":
                pid = int(input("Project ID to delete: "))
                todo.delete_project(pid)
                print("🗑️ Project deleted.")

            elif choice == "4":
                pid = int(input("Project ID to manage: "))
                project = next((p for p in todo.projects if p.id == pid), None)
                if not project:
                    print("Project not found.")
                else:
                    manage_tasks(project)

            elif choice == "0":
                break

        except ValidationError as e:
            print("⚠️ Validation error:", e)
        except NotFoundError as e:
            print("🚫 Not found:", e)
        except Exception as e:
            print("❌ Unexpected error:", e)


if __name__ == "__main__":
    main()
