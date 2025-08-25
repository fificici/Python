tasks = []

def list_tasks():
    for i, task in enumerate(tasks):
        print(f"{i} - {task}")

def add():
    task = input("add a task: ")
    
    tasks.append(task)
    
    return "added task: " + task

def delete():
    list_tasks()
    
    to_delete = int(input("delete a task: "))
    
    deleted_task = tasks[to_delete]
    
    del tasks[to_delete]
    
    return "deleted task: " + deleted_task

def update():
    list_tasks()
    
    to_update = int(input("update a task: "))
    
    new_task = input("type the update: ")
    
    tasks[to_update] = new_task
    
    return "new task: " + new_task

def main():
    
    memory = True
    
    while memory == True:
        
        print("\n===== MENU =====")
        print("1 - list task")
        print("2 - add tasks")
        print("3 - delete task")
        print("4 - uptade")
        print("5 - exit")
        
        option = int(input("choose an option: "))
        
        if option == 1:
            list_tasks()
            
        elif option == 2:
            print(add())
            
        elif option == 3:
            print(delete())
            
        elif option == 5:
            print("bye bye")
            
            memory = False
        
        elif option == 4:
            print(update())
        
        else:
            print("invalid option")
            
main()