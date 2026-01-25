import json

TASKS_FILE = "tasks.json"


# Gestion du fichierr
def load_tasks():
    try:
        with open(TASKS_FILE, "r") as file:
            return json.load(file)
    except FileNotFoundError:
        return []


def save_tasks(tasks):
    with open(TASKS_FILE, "w") as file:
        json.dump(tasks, file, indent=4)


# Fonctions principales 
def add_task(tasks):
    title = input("Nom de la tâche : ")
    task = {
        "title": title,
        "done": False
    }
    tasks.append(task)
    save_tasks(tasks)
    print("✅ Tâche ajoutée !")


def list_tasks(tasks):
    if not tasks:
        print("📭 Aucune tâche.")
        return

    print("\n📋 Liste des tâches :")
    for index, task in enumerate(tasks, start=1):
        status = "✔" if task["done"] else "✘"
        print(f"{index}. [{status}] {task['title']}")


def complete_task(tasks):
    list_tasks(tasks)
    try:
        choice = int(input("Numéro de la tâche à terminer : "))
        tasks[choice - 1]["done"] = True
        save_tasks(tasks)
        print("🎉 Tâche marquée comme terminée.")
    except (ValueError, IndexError):
        print("❌ Choix invalide.")


def delete_task(tasks):
    list_tasks(tasks)
    try:
        choice = int(input("Numéro de la tâche à supprimer : "))
        removed = tasks.pop(choice - 1)
        save_tasks(tasks)
        print(f"🗑️ Tâche supprimée : {removed['title']}")
    except (ValueError, IndexError):
        print("❌ Choix invalide.")


# Menu principal
def main():
    tasks = load_tasks()

    while True:
        print("\n--- 🧠 Gestionnaire de tâches ---")
        print("1. Ajouter une tâche")
        print("2. Lister les tâches")
        print("3. Marquer une tâche comme terminée")
        print("4. Supprimer une tâche")
        print("5. Quitter")

        choice = input("Choix : ")

        if choice == "1":
            add_task(tasks)
        elif choice == "2":
            list_tasks(tasks)
        elif choice == "3":
            complete_task(tasks)
        elif choice == "4":
            delete_task(tasks)
        elif choice == "5":
            print("👋 Au revoir !")
            break
        else:
            print("❌ Choix invalide.")


# Point d’entrée
if __name__ == "__main__":
    main()