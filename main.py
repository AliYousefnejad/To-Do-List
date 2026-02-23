import heapq
import itertools


def get_input(Option):
    return input(Option).strip()

counter = itertools.count()

def Add_task(heap):
    new_task = input("What is your task?\n").strip()

    if any(task['title'].lower() == new_task.lower() for _, _, task in heap):
            print("It's already exits on your schedule.")
            print("\n")
            return
    
    try:   
        priority = int(input("Set priority (1 = highest): \n"))
    except ValueError:
        print("Please enter a valid number for priority ! \n")
        return

    task = {
        "title": new_task,
        "done": False
    }
    heapq.heappush(heap, (priority, next(counter), task))
    print(f"{new_task} Added with priority {priority} !")
    print("\n")

def Remove(heap):
    Rem_task = input("Which tasks do you want to remove? \n").strip()
    temp = []
    
    removed = False
    while heap:
        item = heapq.heappop(heap)

        if item[2]["title"].lower() == Rem_task.lower():
            removed = True
            print(f"{Rem_task} Removed !")
            print("\n")
            break
        temp.append(item)

    for item in temp:
        heapq.heappush(heap, item)

    if not removed:
        print("Task not found !")


def Task_list(heap):
    print("\n")
    if not heap:
        print("No tasks yet. \n")
        return
    
    sorted_task = sorted(heap)

    for i, (priority, _, task) in enumerate(sorted_task, start=1):
        status = "✅" if task["done"] else "❌"
        print(f"{i}. [{priority}] {task['title']} {status}")
    print()


def Task_done(heap):#wirte it 
    Task_list(heap)
    print("\n")
    done = input("Which Task done :\n").strip()

    temp = []
    found = False

    while heap:
        priority, cid, task = heapq.heappop(heap)
        if task['title'].lower() == done.lower():
            task['done'] = True
            found = True
            heapq.heappush(heap, (priority, cid, task))
            print(f"{task['title']} is done !\n")
            break
        temp.append((priority, cid, task))


    for item in temp:
        heapq.heappush(heap, item)


    if not found:
        print(f"{done} not found.\n")

    
def Exit():
    print("\nGood Luck Buddy !\n")


def Menu():
    heap = []

    while True:
        print_Menu()
    
        Option = get_input("Choose your option:\n")


        if Option == "1":
            Add_task(heap)
        elif Option == "2":
            Remove(heap)
        elif Option == "3":
            Task_list(heap)
            print("\n")
        elif Option == "4":
            Task_done(heap)    
        elif Option == "0":
            Exit()
            break
        else:
            print("Invalid Option !")
        


def print_Menu():
    print("1. Add new task")
    print("2. Remove task")
    print("3. Task List")
    print("4. Done tasks")
    print("0. Exit")





if __name__ == '__main__':
    Menu()
