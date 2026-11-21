import random

def roll():
    roll_1 = random.randint(1,6)
    roll_2 = random.randint(1,6)
    return tuple([roll_1,roll_2])

while True:
    choice = input('Roll the dice(y/n): ').lower()
    if choice == 'y':
        print(roll())    
    elif choice == 'n':
        print('Thanks for playing')
        break
    else:
        print('Invalid choice')

    print('Im gay')

