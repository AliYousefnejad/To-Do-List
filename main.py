import heapq
import itertools
import os

# --- UI CONSTANTS ---
C_BASE = "\033[0m"
C_BOLD = "\033[1m"
C_GREEN = "\033[92m"
C_RED = "\033[91m"
C_CYAN = "\033[96m"
C_YELLOW = "\033[93m"

def clear_screen():
    # Clears the terminal for a cleaner look
    os.system('cls' if os.name == 'nt' else 'clear')

def print_header(text):
    print(f"{C_CYAN}{'═'*40}{C_BASE}")
    print(f"{C_BOLD}{C_CYAN}  {text.upper()}  {C_BASE}")
    print(f"{C_CYAN}{'═'*40}{C_BASE}")

# --- CORE LOGIC (UNTOUCHED BUT STYLED) ---

counter = itertools.count()

def get_input(Option):
    return input(f"{C_BOLD}{C_YELLOW}{Option}{C_BASE} ").strip()

def Add_task(heap):
    print_header("Add New Task")
    new_task = input(f"📝 What is your task?\n{C_CYAN}» {C_BASE}").strip()

    if any(task['title'].lower() == new_task.lower() for _, _, task in heap):
            print(f"\n{C_RED}⚠ It's already exists on your schedule.{C_BASE}\n")
            return
    
    try:   
        priority = int(input(f"🔢 Set priority (1 = highest):\n{C_CYAN}» {C_BASE}"))
    except ValueError:
        print(f"\n{C_RED}❌ Please enter a valid number for priority!{C_BASE}\n")
        return

    task = {
        "title": new_task,
        "done": False
    }
    heapq.heappush(heap, (priority, next(counter), task))
    print(f"\n{C_GREEN}✔ {new_task} Added with priority {priority}!{C_BASE}\n")

def Remove(heap):
    Task_list(heap)
    print_header("Remove Task")
    Rem_task = input(f"🗑 Which tasks do you want to remove?\n{C_CYAN}» {C_BASE}").strip()
    temp = []
    
    removed = False
    while heap:
        item = heapq.heappop(heap)
        if item[2]["title"].lower() == Rem_task.lower():
            removed = True
            print(f"\n{C_RED}🗑 {Rem_task} Removed!{C_BASE}\n")
            break
        temp.append(item)

    for item in temp:
        heapq.heappush(heap, item)

    if not removed:
        print(f"\n{C_RED}❓ Task not found!{C_BASE}\n")

def Task_list(heap):
    print_header("Your Task List")
    if not heap:
        print(f"{C_YELLOW}No tasks yet. Enjoy your free time!{C_BASE}\n")
        return
    
    sorted_task = sorted(heap)

    print(f"{C_BOLD}{'ID':<4} {'PRIO':<6} {'STATUS':<8} {'TASK'}{C_BASE}")
    print(f"{C_CYAN}{'-'*40}{C_BASE}")
    
    for i, (priority, _, task) in enumerate(sorted_task, start=1):
        status = "✅ Done" if task["done"] else "❌ Pending"
        color = C_GREEN if task["done"] else C_BASE
        print(f"{color}{i:<4} [{priority:<2}] {status:<8} {task['title']}{C_BASE}")
    print()

def Task_done(heap):
    Task_list(heap)
    done = input(f"🎯 Which Task is done? (Enter Title)\n{C_CYAN}» {C_BASE}").strip()

    temp = []
    found = False

    while heap:
        priority, cid, task = heapq.heappop(heap)
        if task['title'].lower() == done.lower():
            task['done'] = True
            found = True
            heapq.heappush(heap, (priority, cid, task))
            print(f"\n{C_GREEN}⭐ Nice! {task['title']} is marked as done!{C_BASE}\n")
            break
        temp.append((priority, cid, task))

    for item in temp:
        heapq.heappush(heap, item)

    if not found:
        print(f"\n{C_RED}❌ '{done}' not found.{C_BASE}\n")

def Exit():
    print(f"\n{C_CYAN}👋 Good Luck Buddy! See you soon.{C_BASE}\n")

def Menu():
    heap = []
    clear_screen()
    while True:
        print_Menu()
        Option = get_input("Choose your option:")

        if Option == "1":
            clear_screen()
            Add_task(heap)
        elif Option == "2":
            clear_screen()
            Remove(heap)
        elif Option == "3":
            clear_screen()
            Task_list(heap)
        elif Option == "4":
            clear_screen()
            Task_done(heap)    
        elif Option == "0":
            Exit()
            break
        else:
            print(f"\n{C_RED}Invalid Option!{C_BASE}\n")

def print_Menu():
    print(f"{C_CYAN}┌──────────────────────────────────────┐{C_BASE}")
    print(f"{C_CYAN}│{C_BASE}  {C_BOLD}🚀 TASK MANAGER PRO{C_BASE}                 {C_CYAN}│{C_BASE}")
    print(f"{C_CYAN}├──────────────────────────────────────┤{C_BASE}")
    print(f"{C_CYAN}│{C_BASE}  1. ➕ Add new task                  {C_CYAN}│{C_BASE}")
    print(f"{C_CYAN}│{C_BASE}  2. ➖ Remove task                   {C_CYAN}│{C_BASE}")
    print(f"{C_CYAN}│{C_BASE}  3. 📋 View Task List                {C_CYAN}│{C_BASE}")
    print(f"{C_CYAN}│{C_BASE}  4. ✔️ Mark Task Done                 {C_CYAN}│{C_BASE}")
    print(f"{C_CYAN}│{C_BASE}  0. 🚪 Exit                          {C_CYAN}│{C_BASE}")
    print(f"{C_CYAN}└──────────────────────────────────────┘{C_BASE}")

if __name__ == '__main__':
    Menu()
