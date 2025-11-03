#Todolist
select_option = str("Select an option:[ADD | VIEW | DELETE | EXIT]")
print(select_option)
todolist = []

def add(todolist):
    new_task = input("Enter new task here: ")
    todolist.append(new_task)
    print(f'"{new_task}" was added')
    print(select_option)

def view(todolist):
    print("====TODOLIST====")
    for i in (todolist):
        print(i)
    print('================')
    print(select_option)

def delete(todolist):
    print("Select a delete option:[CLEAR | DELETE]\n\"CLEAR\": Deletes all items\n\"DELETE\": Deletes a selected item")
    delete_option = input()
    if delete_option.lower() == 'clear':
        todolist.clear()
        print("Cleared all items")
        print(select_option)
    elif delete_option.lower() == 'delete':
        print("====TODOLIST====")
        for i, task in enumerate(todolist):
            print(f"{i}:{task}")
        print('================')
        delete_task = int(input('Select a line to delete: '))
        if 0 <= delete_task < len(todolist):
            del todolist[delete_task]
            print(f'Line {delete_task} was removed')
        else:
            print('ERROR: invalid number')
        print(select_option)
    else:
        print("ERROR: undefined option")

while True:
    option = input()

    if option.lower() == 'add':
        add(todolist)
    elif option.lower() == 'view':
        view(todolist)
    elif option.lower() == 'exit':
        break
    elif option.lower() == 'delete':
        delete(todolist)
    else:
        print("ERROR: undefined option")