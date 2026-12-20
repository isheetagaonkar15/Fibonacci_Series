def fibonacci():
    while True:
        try:
            position = int(input("Enter the Position in integer : "))
             
            if position <= 0:
                  print("Enter the positive Number.\n")
                  continue
            elif position == 1:
                print("Fibonacci No. at given position :", 0)
            elif position == 2:
                print("Fibonacci No. at given position :", 1)
            else:
                first, second = 0, 1
                for _ in range(position - 2):
                    third = first + second
                    first = second
                    second = third
                print("Fibonacci No. at given position :", third)

            again = input("Do you want to try again (y/n) : ").lower()
            if again != "y":
                print("Program ended")
                break
            print()

        except ValueError:
            print("Wrong input, please enter an integer...\n")
            continue
        except KeyboardInterrupt:
            print("\nYou have interrupted the keyboard.")
            break
fibonacci()

