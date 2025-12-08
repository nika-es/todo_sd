from app.services.project_service import ProjectService
from app.services.task_service import TaskService


def task_menu(project_id: int, task_service: TaskService):
    """Interactive task management menu."""
    while True:
        print(f"\n📌 Managing Tasks for Project ID {project_id}")
        print("1. Add Task")
        print("2. List Tasks")
        print("3. Edit Task")
        print("4. Delete Task")
        print("5. Change Task Status")
        print("0. Back")

        choice = input("Choose an option: ").strip()

        if choice == "1":
            title = input("Task title: ").strip()
            desc = input("Task description: ").strip()
            deadline = input("Deadline (YYYY-MM-DD or leave empty): ").strip() or None

            try:
                task = task_service.add_task(
                    project_id=project_id,
                    title=title,
                    description=desc,
                    deadline=deadline
                )
                print("✅ Task added:", task)
            except Exception as e:
                print("❌ Error:", e)

        elif choice == "2":
            tasks = task_service.list_tasks(project_id)
            if not tasks:
                print("No tasks.")
            else:
                for t in tasks:
                    print(f"ID={t.id} | {t.title} | {t.status} | Deadline={t.deadline}")

        elif choice == "3":
            task_id = input("Task ID to edit: ").strip()
            new_title = input("New title (empty = skip): ").strip() or None
            new_desc = input("New desc (empty = skip): ").strip() or None
            new_deadline = input("New deadline (YYYY-MM-DD or empty): ").strip() or None
            new_status = input("New status (todo/doing/done or empty): ").strip() or None

            try:
                task = task_service.edit_task(
                    task_id=task_id,
                    title=new_title,
                    description=new_desc,
                    deadline=new_deadline,
                    status=new_status
                )
                print("✏️ Task updated:", task)
            except Exception as e:
                print("❌ Error:", e)

        elif choice == "4":
            task_id = input("Task ID to delete: ").strip()
            try:
                task_service.delete_task(task_id)
                print("🗑️ Task deleted.")
            except Exception as e:
                print("❌ Error:", e)

        elif choice == "5":
            task_id = input("Task ID: ").strip()
            new_status = input("New status (todo/doing/done): ").strip()

            try:
                task = task_service.change_status(task_id, new_status)
                print("🔄 Status updated:", task)
            except Exception as e:
                print("❌ Error:", e)

        elif choice == "0":
            return

        else:
            print("Invalid choice.")


def main_menu():
    """Main menu for managing projects."""
    project_service = ProjectService()
    task_service = TaskService()

    while True:
        print("\n===== TO-DO LIST APP =====")
        print("1. Create Project")
        print("2. List Projects")
        print("3. Delete Project")
        print("4. Manage Tasks in a Project")
        print("0. Exit")

        choice = input("Choose an option: ").strip()

        if choice == "1":
            name = input("Project name: ").strip()
            desc = input("Project description: ").strip()

            try:
                project = project_service.create_project(name, desc)
                print("✅ Project created:", project)
            except Exception as e:
                print("❌ Error:", e)

        elif choice == "2":
            projects = project_service.list_projects()
            if not projects:
                print("No projects.")
            else:
                for p in projects:
                    print(f"ID={p.id} | {p.name} | {p.description}")

        elif choice == "3":
            pid = input("Project ID to delete: ").strip()
            try:
                project_service.delete_project(pid)
                print("🗑️ Project deleted.")
            except Exception as e:
                print("❌ Error:", e)

        elif choice == "4":
            pid = input("Project ID: ").strip()
            exists = project_service.get_project(pid)

            if not exists:
                print("❌ Project not found.")
            else:
                task_menu(pid, task_service)

        elif choice == "0":
            print("👋 Goodbye!")
            return

        else:
            print("Invalid choice.")
