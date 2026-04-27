from game import stone_paper_scissors

while True:
    print("\n--- GAME MENU ---")
    print("1. Stone")
    print("2. Paper")
    print("3. Scissors")
    print("4. Exit Game")

    choice = input("Enter choice: ")
    if not choice.isdigit():
        print("*** Please enter number of your choice ***")
        continue
    
    choice=int(choice)

    if choice == 1:
        print(stone_paper_scissors("stone"))

    elif choice == 2:
        print(stone_paper_scissors("paper"))

    elif choice == 3:
        print(stone_paper_scissors("scissors"))
    elif choice == 4:
        print("---Exiting Game---")
        break
    else:
        print("*** Please enter a valid choice ***")

