def check_fast_lane(minutes_left, items, teacher_pass):

    if teacher_pass:
        return "Fast lane approved"

    elif minutes_left < 10 and items <= 3:
        return "Fast lane approved"

    else:
        return "Use regular line"


students_in_line = [
    {"name": "Marco", "minutes_left": 8, "items": 2, "teacher_pass": False},
    {"name": "Diane", "minutes_left": 15, "items": 1, "teacher_pass": False},
    {"name": "Kyle", "minutes_left": 5, "items": 6, "teacher_pass": False},
    {"name": "Ella", "minutes_left": 20, "items": 5, "teacher_pass": True},
]

approved = 0

for student in students_in_line:

    result = check_fast_lane(
        student["minutes_left"],
        student["items"],
        student["teacher_pass"]
    )

    print(student["name"], "-", result)

    if result == "Fast lane approved":
        approved += 1

    else:
        print("Minutes left:", student["minutes_left"])
        print("Please use the regular line.")

print()
print("Total students approved:", approved)



#5.Explain in 5-9 sentences
#Rule-based programs need clear override rules because not all conditions have the same level of importance. A special rule like a teacher's pass should be checked first because it can change the normal decision. If Aliah forgets to check the override condition, the program may give the wrong result to some students. For example, Ella might be sent to the regular line even though her teacher's pass allows her to use the fast lane. When two rules conflict, the program should follow the rule with higher priority. If the cafeteria is closed, that rule should be placed before the teacher's pass because the closure affects everyone. Aliah can add a condition for the cafeteria status before checking the other requirements. This makes the program more accurate and easier to manage.