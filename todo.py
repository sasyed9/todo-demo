tasks = []

def add_task(task):
    tasks.append(task)
    print(f"Added: {task}")

def delete_task(task):
    if task in tasks:
        tasks.remove(task)
        print(f"Deleted: {task}")


if __name__ == "__main__":
    add_task("Finish homework")
