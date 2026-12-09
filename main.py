from task_utils import add_task, get_pending_tasks, get_progress, mark_task_complete
from validation import is_valid_task_id, is_valid_title


def display_menu() -> None:
    """Print available menu options."""
    print("\n=== Task Management System ===")
    print("1. Add Task")
    print("2. Mark Task as Complete")
    print("3. View Pending Tasks")
    print("4. Track Progress")
    print("5. Exit")


def main() -> None:
    """Run the interactive task management loop."""
    tasks: list[dict] = []

    while True:
        display_menu()
        choice = input("Select an option (1-5): ").strip()

        if choice == "1":
            title = input("Enter task title: ")
            if not is_valid_title(title):
                print("Invalid title. Enter a non-empty task description.")
                continue
            created = add_task(tasks, title)
            print(f"Added task #{created['id']}: {created['title']}")

        elif choice == "2":
            raw_id = input("Enter task ID to complete: ").strip()
            if not is_valid_task_id(raw_id):
                print("Invalid ID. Enter a positive number.")
                continue
            task_id = int(raw_id)
            if mark_task_complete(tasks, task_id):
                print(f"Marked task #{task_id} as complete.")
            else:
                print(f"No task found with ID #{task_id}.")

        elif choice == "3":
            pending = get_pending_tasks(tasks)
            if not pending:
                print("No pending tasks.")
            else:
                print("Pending tasks:")
                for task in pending:
                    print(f"  [{task['id']}] {task['title']}")

        elif choice == "4":
            completed, total, percent = get_progress(tasks)
            print(f"Progress: {completed}/{total} completed ({percent:.1f}%).")

        elif choice == "5":
            print("Goodbye.")
            break

        else:
            print("Invalid choice. Pick a number from 1 to 5.")


if __name__ == "__main__":
    main()