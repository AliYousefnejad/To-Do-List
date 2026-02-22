def get_input(Option):
    return input(Option).strip()

def Add_task(task):
    new_task = input("What is your task?\n").strip()

    if new_task in (t.lower() for t in task):
        print("It's already exits on your schedule.")
        print("\n")
        return
        
    task.append(new_task)
    print(f"{new_task} Added !")
    print("\n")

def Remove(task):
    Rem_task = input("Which tasks do you want to remove? \n").strip()
    if Rem_task in task:
        task.remove(Rem_task)
        print(f"{Rem_task} Removed !")
        print("\n")

    print("Task not found !")


def Task_list(task):
    print("\n")
    if not task:
        print("No tasks yet. \n")
        return

    for index, t in enumerate(task, start=1):
        print(f"{index}. {t}")


def Task_done(task):#wirte it
    return

    
def Exit():
    print("Good Luck Buddy !")

def Menu():
    task = []

    while True:
        print_Menu()
    
        Option = get_input("Choose your option:\n")


        if Option == "1":
            Add_task(task)
        elif Option == "2":
            Remove(task)
        elif Option == "3":
            Task_list(task)
            print("\n")
        elif Option == "0":
            Exit()
        else:
            print("Invalid Option !")
        


def print_Menu():
    print("1. Add new task")
    print("2. Remove task")
    print("3. Task List")
    print("0. Exit")





if __name__ == '__main__':
    Menu()
