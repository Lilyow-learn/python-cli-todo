import json
import sys
from pathlib import Path

DATA_FILE = Path("todo.json")

def load_tasks():
    if not DATA_FILE.exists():
        return []
    with open(DATA_FILE, "r") as f:
        return json.load(f)


def save_tasks(tasks):
    with open(DATA_FILE, "w") as f:
        json.dump(tasks, f, indent=2)

def add_task(task_text):
    if not task_text.strip():
        print("Error: task tidak boleh kosong ❌")
        return

    tasks = load_tasks()
    new_id = tasks[-1]["id"] + 1 if tasks else 1

    tasks.append({
        "id": new_id,
        "task": task_text,
        "done": False
    })

    save_tasks(tasks)
    print("Task ditambahkan ✅")

def list_tasks():
    tasks = load_tasks()
    if not tasks:
        print("Belum ada task.")
        return

    for task in tasks:
        status = "✔" if task["done"] else " "
        print(f'{task["id"]}. [{status}] {task["task"]}')

def mark_done(task_id):
    tasks = load_tasks()
    for task in tasks:
        if task["id"] == task_id:
            task["done"] = True
            save_tasks(tasks)
            print("Task selesai 🎉")
            return
    print("Task tidak ditemukan ❌")

def delete_task(task_id):
    tasks = load_tasks()
    new_tasks = [task for task in tasks if task["id"] != task_id]

    if len(new_tasks) == len(tasks):
        print("Task tidak ditemukan ❌")
        return

    save_tasks(new_tasks)
    print("Task dihapus 🗑️")

def main():
    if len(sys.argv) < 2:
        print("Usage: add | list | done")
        return

    command = sys.argv[1]

    if command == "add":
        add_task(" ".join(sys.argv[2:]))

    elif command == "list":
        list_tasks()

    elif command == "done":
        if len(sys.argv) < 3:
            print("Error: masukkan ID task ❌")
            return

        try:
            task_id = int(sys.argv[2])
        except ValueError:
            print("Error: ID harus angka ❌")
            return

        mark_done(task_id)
    elif command == "delete":
        if len(sys.argv) < 3:
            print("Error: masukkan ID task ❌")
            return

        try:
            task_id = int(sys.argv[2])
        except ValueError:
            print("Error: ID harus angka ❌")
            return

        delete_task(task_id)


    else:
        print(f"Command '{command}' tidak dikenal ❌")
        print("Gunakan: add | list | done")


        
if __name__ == "__main__":
    main()
