#Build: A task manager.
#Add tasks.
#Delete tasks.
#Display tasks.
#Save tasks to a file.

tasks = []

while True:
    print("\n===TASK MANAGER===")
    
    print("\n1. Add Task.")
    print("2. Delete Task")
    print("3. View Tasks")
    print("4. Save Task to a file")
    print("5. Exit")
    
    choice = input("\nEnter an option: ")
    
    if choice == "1":
        name = input("Enter task name: ")
        additionals = input("Enter additonal details of the task: ")
        tasks.append({"name": name, "additionals": additionals})
        print("Task added Successfully.")
        
    elif choice == "2":
        name = input("Enter name of task to delete: ")
        
        for task in tasks:
            if task["name"] == name:
                tasks.remove(task)
                print("Task deleted.")
                break
        else:
            print("Task not found.")
    
    elif choice == "3":
        if not tasks:
            print("No task found.")
        else:
            names = [
                f"{i}: {task['name']} -        {task['additionals']}"
                for i, task in enumerate(tasks, 1)
            ]

            for item in names:
                print(item)
       # if not tasks:
            #print("No task found.")
       # else:
            #for i, task in enumerate(tasks, 1):
                 #print(f"{i}: {task['name']} - {task['additionals']} ")
                 
    elif choice == "4":
     file = open('task.txt', 'w')
     if tasks:
         for task in tasks:
                  file.write(f"{task['name']} - {task['additionals']} \n")
         print("Tasks saved successfully.")
     else:
          print("Nothing to save")
     
    elif choice == "5":
       print("Goodbye")
       break
     
    else:
         print("Invalid option")
 
         