def check_borrowing(overdue_books, status):
    if overdue_books == "yes":
        return "Not allowed: overdue books"

    elif status == "suspended":
        return "Not allowed: suspended account"

    else:
        return "Borrowing allowed"


borrowed_students = 0

while True:

    name = input("Enter student name (or 'exit' to stop): ").strip()

    if name.lower() == "exit":
        break

    overdue = input("Has overdue books? (yes/no): ").strip().lower()
    status = input("Status (active/suspended): ").strip().lower()
    books = int(input("How many books to borrow?: "))

    result = check_borrowing(overdue, status)

    if result == "Borrowing allowed":

        if books <= 0:
            print(name, "- Error: Number of books must be greater than 0.")

        elif books > 3:
            print(name, "- Warning! Only 3 books are allowed.")
            print(name, "can borrow 3 books only.")
            borrowed_students += 1

        else:
            print(name, "- Borrowing allowed.")
            borrowed_students += 1

    else:
        print(name, "-", result)

print()
print("Total students allowed to borrow:", borrowed_students)


#number 6-8
#This library kiosk program follows specific rules to decide if a student can borrow books. It makes sure that students with overdue books are stopped first because they need to return them before borrowing again. It also checks the account status to prevent suspended students from borrowing. The program uses simple conditions to make the decision easier and avoid mistakes. It accepts different ways of typing answers by converting the input to lowercase. The limit of 3 books helps the library control how many books a student can borrow at one time. Overall, the program makes the borrowing process faster and more organized.
