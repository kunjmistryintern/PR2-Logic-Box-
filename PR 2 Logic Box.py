# PR2 LOGIC BOX
# Name Kunj Mistry
# GR ID : 12078
# Batch : RW6
# Date : 07/11/25

print ("Welcome to the pattern generator and number analyzer")

print ("Select an option:")
print ("1. Generate a pattern")
print ("2. Analyze a rangeof numbers")
print ("3. Exit")


while True:
    choice = int(input("Enter your choice: "))
    if choice < 1 or choice > 3:
        print("Invalid choice. Please select a valid option.")
    match choice:
        case 1:
            n = int(input("Enter the number of rows for the pattern: "))
            for i in range (1, n+1):
                print ("* " * i)
                print()
                continue

        case 2:
            start = int(input("Enter the start of the range: "))
            end = int(input("Enter the end of the range: "))
            for num in range(start, end + 1):
                if num % 2 == 0:
                    print ("Number", num, "is even")
                else:
                    print ("Number" ,num ,"is odd")
            print ("sum of all number from ",start, "to",end, "is" ,sum(range(start, end + 1)))

        case 3:
            print("Exiting the program. Goodbye!")
            break

