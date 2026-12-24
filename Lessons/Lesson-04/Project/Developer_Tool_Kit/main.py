from toolkit import countChar as cc
from toolkit import countWords as cw
from toolkit import square_root as sr
from toolkit import check_even_odd as ceo
from toolkit import random_num as rn


print("================================")
print("       DEVELOPER TOOLKIT")
print("================================")

choice = 0

while choice != 4:
    print("\n\n1. Text Analyzer\n2. Number Utility\n3. Random Generator\n4. Exit\n")
    try:
        choice = int(input("\n\nChoose an option: "))
    except ValueError:
        print("Choose Correct Option")
    else:
        if choice == 1:
            text = input("Enter a Sentence: ")
            print(f'Charachters: {cc(text)} \n Words: {cw(text)}')
        elif choice == 2:
            try:
                num = int(input("Enter the number: "))
            except ValueError:
                print("Wrong Input")
            else:
                print("Square Root: ",sr(num))
                print(f'{num} is  {ceo(num)}')
        elif choice == 3:
            print(rn())
        elif choice == 4:
            print("Exiting....")
        else:
            print('Wrong Input')

