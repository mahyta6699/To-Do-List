# To List Tasks
tasks = []

# To Get And Save Tasks Until User Type 'OK'
def add_task():
    print('If You Mentioned All Your Tasks ==> Type <OK>')
    while True:
        task = input('Enter Your New Task!\n==> ')
        
        if task.lower() == 'ok':
            break
        tasks.append(task)
        print(f'**{task}** Has Been Added Successfully')
        
        
# To Show Tasks And If Every Tasks Are Done Separate Them From Undone Tasks
def show_task():
    if not tasks:
        print('There is No Tasks Yet!')
    else:
        print('Here is Your Tasks To Do!')
        for index , task in enumerate(tasks): 
            print(F'{index + 1} --> {task}')
    
    # To List Done Tasks
    dones = []
    if len(tasks) > 0:
        print('If You Done Any Of Tasks , Type The Numbers Below!')
        print('Separate Nmbers With Space!')
        print('Type (0) If You Haven\'t Done Any Of Them!')
        user_input = input('--> ')

        if user_input == '0':
            return
        try:
            number = list(map(int , user_input.split()))
        except ValueError:
            print('Invalid Input!\nPlease Type Only Numbers!')

        for num in number:
            if 1 <= num <= len(tasks):
                dones.append(tasks[num - 1])

        removed_count = 0

        for num in sorted(number):
            index = num - 1 - removed_count
            if 0 <= index < len(tasks):
                tasks.pop(index)
                removed_count += 1

    for done in dones:
        print(f'{done} ==> ✅')
    
# Main Function       
def to_do_list():
    print('Let\'s List Your Today\'s Tasks!')

    while True:   
        print('-' * 30) 
        print('Choose a Number :')
        print('1) Add a New Task')
        print('2) Show Tasks List')
        print('3) Exit')
        choice = int(input('==> '))

        if choice == 1:
            add_task()

        elif choice == 2:
            show_task()
            
        elif choice == 3:
            break
        else:
            print('Not Valid Number\nTry Again!')
            

to_do_list()

