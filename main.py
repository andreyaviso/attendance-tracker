import os

# This file is used to save the attendance data being inputted by the user
file_attendance = "attendance_data.txt"


def load_students():
    """
    This function essentially will read students names along with their attendance
    records (P,A,L) from the file (attendance_data.txt)
    """

    # we first check if the file exists in the os using the os.path.exists().
    if os.path.exists(file_attendance):

        # reads all lines in file using file.readlines() and store in a list labelled "data"
        with open(file_attendance, "r") as file:
            data = file.readlines()

        """ 
        In this part of the code, we are establishing two sets of data. One consists of "Students", which contain
        the names of students. The other is the attendance records, which will record the attendance status of each
        student per session.
        """
        if data:

            # By using the split function, we split by the colon, so that we can separate the names and the attendance status's
            # by using index[0] we obtain the names
            # our for loop will iterate through each line in our data file
            students = [line.split(":")[0] for line in data]

            # by using index[1], we obtain the attendance records
            attendance_records = {
                line.split(":")[0]: line.split(":")[1].strip().split(",")
                # we then take the the list of attendance records and split it by the comma; [P, A, L] --> ["P", "A", "L"]
                # we do this so that our data is more manageable and structured, compared to having a single long string.
                for line in data
            }

            print("\nLoaded students from file.")

            """ 
            By returning students and attendance_records from the function, we create variables that store the loaded data,
            and can now be used throughout the whole program when referenced.
            """
            return students, attendance_records

    # if the file happens to be not found, the user will be notified
    print("\nNo existing data found. Lets start by Adding Students!")
    return [], {}


def save_students(students, attendance_records):
    """
    The purpose and responsibility of this funcion is to save the current list of students
    along with their records for attendance to the attendance_data.txt file, so that
    the information and data carrys on whenever the program runs
    """
    # students: list of names
    # attendance_records: dictionary that stores attendance status for every time attendace is being taken

    with open(file_attendance, "w") as file:
        for student in students:

            # get attendance record for student
            attendance_list = attendance_records.get(student, [])

            # convert list to comma-separated string
            # example: ["P", "A", "P] --> "P,P,A,P"
            attendance_string = ",".join(attendance_list)

            # writes students name and record to file
            # is written in this format: Name: attendance1, attendance2, attendance3, etc.
            file.write(f"{student}:{attendance_string}\n")


def add_student(students, attendance_records):
    """This function will add new names of students to the tracker"""

    # while loop being true allows the user to add students until they decide to stop.
    while True:

        # asks user to input name of student they want to add to attendance
        name = input("Enter the student's name: ").strip()

        # checks if input contains only alphabetical characters, as we do not want numerical inputs.
        if not name.isalpha():
            print("Invalid input. Please enter a name with only letters.")
            continue

        # if student is already a name that has been added in the attendance, user will be notified
        # this prevents duplicate entries of names to the attendance
        if name in students:
            print(f"{name} is already in the tracker.")

        else:
            students.append(name)  # adds student name to the list

            # creates an empty list for the student in attendance_record to store the student's attendance information
            attendance_records[name] = []
            print(f"Added {name} to the tracker.")

        # allows user to keep adding name of students if they desire
        continue_adding = (
            input(
                "\nDo you want to add another student? \n(Y for Yes/ Any other Key for No): "
            )
            .strip()
            .lower()
        )

        if continue_adding != "y":
            break


def mark_attendance(students, attendance_records):
    """The function marks the attendance for all students"""

    # check if there are names of students in our data tracker
    # if the list is empty, prompt user to add students first to be able to have students to mark
    if not students:
        print("No students in the tracker. Add students first.")
        return

    # this loop allows user to mark attendance for multiple sessions
    while True:
        print("\nMark attendance for the session:")

        # iterate through every student and input their attendance status for the session
        for student in students:

            """
            our inner while loop purpose is to repeatedly prompt user to provide a valid input of
            either characters P, A or L, in order to properly mark students attendance. If input is valid,
            the loop will break. If input is invalid, the program will loop back.
            """

            while True:
                status = (
                    input(f"Mark attendance for {student} (P/A/L): ")
                    .strip()
                    .upper()
                )

                # if input is valid, the status of student's attendance will be appended to their record in our file.
                if status in {"P", "A", "L"}:
                    attendance_records[student].append(status)
                    break  # once this inner loop breaks, we will loop back to our outer while loop and iterate to the next student in students

                # if input is invalid, our inner loop will continue looping and prompt the user to provide a valid input for the specific student.
                else:
                    print(
                        "Invalid input. Use 'P' for Present, 'A' for Absent, or 'L' for Late."
                    )

        # Prompt the user to continue marking attendance for another session or to stop
        keep_marking = (
            input(
                "\nDo you want to mark attendance for another session? \n(Y for Yes/ Any other Key for No): "
            )
            .strip()
            .lower()
        )
        if keep_marking != "y":
            break


def calculate_attendance(students, attendance_records):
    """This function will calculate and display attendance percentages of each student."""

    if not students:
        print("No students in the tracker. Add students first.")
        return

    while True:
        print("\nAttendance Summary with Student's rate: ")

        # loop through each student to calculate their attendance percentage
        for student in students:

            # retrieve the total number of sessions for each student using the len() function
            # the .get(student, []) function allows us to obtain their attendance status; example [P, A, P ,L]. The [] is default value returned when a student's name isn't found.
            # by using the len() and .get() fucntion together, we can obtain the number of sessions by counting the number of attendance status's recorded.
            total_sessions = len(attendance_records.get(student, []))

            # if student has no sessions recorded, their percentage will automatically be 0
            if total_sessions == 0:
                percentage = 0

            else:

                """
                Count the how many times student was present by using the count function,
                and finding how many times "P" shows up in their attendance records
                """
                present_count = attendance_records[student].count("P")
                late_count = attendance_records[student].count("L")

                """"
                calculate the percentage of their attendance by dividing their 
                total attendance percentage mark by the total sessions, and multiplying by 100.
                
                Present = 1 full mark; 
                Late = 0.5 of a mark; 
                """
                total_count = present_count + (late_count * 0.5)
                percentage = (total_count / total_sessions) * 100

            # output the name of student, along with their calculated percentage rounded to 2 decimal places
            print(f"{student}: {percentage:.2f}% attendance")

        # prompt user to calculate and output attendance percentages again or to stop and return to main menu
        calculate_again = (
            input(
                "\nDo you want to calculate attendance percentage for another session? \n(Y for Yes/ Any other Key for No): "
            )
            .strip()
            .lower()
        )
        if calculate_again != "y":
            break


def find_low_attendance(students, attendance_records, threshold=75):
    """Identify students with attendance below a certain percentage"""

    while True:
        print(f"\nStudents with attendance below {threshold}%:")

        """
        loop through each student in list of students and retrieve their attendance
        record. Their total number of attendance records, regardless of their status,
        will be stored in the variable total_sessions. 
        
        Similar to the calculate_attendance mark, we calculate the percentage of 
        the student's attendnace. 
        
        We then check if the percentage is below the threshold (either inputted by user or by default, 75%).
        If percentage is below threshold, it is considered a low attendance.

        """
        for student in students:
            total_sessions = len(attendance_records.get(student, []))
            if total_sessions == 0:
                percentage = 0
            else:
                present_count = attendance_records[student].count("P")
                late_count = attendance_records[student].count("L")

                total_count = present_count + (late_count * 0.5)

                percentage = (total_count / total_sessions) * 100

            if percentage < threshold:
                print(f"- {student}: {percentage:.2f}%")

        # ask user if they want to check low attendance with a new threshold
        check_low_again = (
            input(
                "\nDo you want to check for low attendance again for a different threshold? \n(Y for Yes/ Any other Key for No): "
            )
            .strip()
            .lower()
        )

        if check_low_again == "y":

            # Ask for a new threshold until valid input is provided
            new_threshold = input(
                "Enter a new threshold percentage (e.g., 75 for 75%): "
            ).strip()

            # if input is invalid, user will be prompt to input another value until valid
            while not new_threshold.isdigit() or int(new_threshold) < 0:
                print("Invalid input. Please enter a positive number.")
                new_threshold = input(
                    "Enter a new threshold percentage (e.g., 75 for 75%): "
                ).strip()

            threshold = int(new_threshold)

        else:
            break


def remove_student(students, attendance_records):
    """
    This function allows user to remove a student from the tracker.
    """

    # if there are no students in tracker, there are no students to be removed
    while True:
        if not students:
            print(
                "No students in the tracker to remove. Add some students first."
            )
            return

        # Display the list of students for clarity
        print("\nCurrent Students:")

        # using enumerate to loop through the list of students, starting the index at 1
        for i, student in enumerate(students, start=1):
            print(f"{i}. {student}")
            # "i" will represent the current index of the student, starting at 1
            # "student" will be the name of the student in the list

        # prompt user to enter name they want to remove
        name = input(
            "\nEnter the student's name to remove (case-sensitive): "
        ).strip()

        # once user enters a name of a student in the list, the name will be removed using the .remove method
        # the .pop method as well is used to remove the name from the dictionary
        if name in students:
            students.remove(name)
            attendance_records.pop(name, None)
            # Remove from attendance records
            # The "None" is there to ensure that the program will not crash if name happens to not exist in the dictionary.

            print(f"Removed {name} from the tracker.")

        else:
            print(
                f"{name} is not in the tracker. Please check the name and try again."
            )

        # ask user if they want to remove another student
        remove_again = (
            input(
                "\nDo you want to remove another student? \n(Y for Yes/ Any other Key for No): "
            )
            .strip()
            .lower()
        )
        if remove_again != "y":
            break


def display_menu():
    """This Function simply displays the menu options."""
    print("\nClassroom Attendance Tracker")
    print("1. Add Student")
    print("2. Mark Attendance")
    print("3. Calculate Attendance Percentages")
    print("4. Find Low Attendance Students")
    print("5. Remove Student")
    print("6. Save and Exit")


def main():
    """
    Our main() function acts as the entry point of the program. It ultimately
    serves as a hub tht connects all of our functions together, allowing the user
    to access each function
    """

    #
    students, attendance_records = load_students()

    # program will keep looping until user prompts to exit the program
    while True:

        # calling the display_menu() function will display the menu options
        display_menu()

        # prompt user to choose what they want the program to do based off the value beside from (1-6)
        choice = input("Choose an option (1-6): ").strip()

        """ 
        The user's input determines which specific functions is called and executed
        """
        if choice == "1":
            # input of 1 will execute the add_student function and allow user to add students
            add_student(students, attendance_records)

        elif choice == "2":
            # 2 will execute the mark_attendance function and allow user to mark attendance for the listed students
            mark_attendance(students, attendance_records)

        elif choice == "3":
            # 3 will calculate attendance percentage for each student
            calculate_attendance(students, attendance_records)

        elif choice == "4":
            # 4 will check for students who have a percentage lower than a specific value inputted by user, or by default, 75.

            # the threshold value is established through the users input before calling the function. And by default, if no value is entered, thershold = 75

            # Keep prompting until a valid input is provided
            while True:
                threshold = input(
                    "Enter attendance threshold (default 75): "
                ).strip()

                if threshold.isdigit():  # Check if input contains only digits
                    threshold = int(threshold)
                    if threshold > 0:
                        # Ensure input value is greater than 0
                        break  # Exit loop with valid input
                    else:
                        print(
                            "Invalid input. Please enter a numeric value greater than 0."
                        )

                elif threshold == "":
                    # Default value if input is empty
                    threshold = 75
                    break
                    # Exit loop with default value

                else:
                    print(
                        "Invalid input. Please enter a numeric value greater than 0."
                    )

            # Call the function with the validated threshold
            find_low_attendance(students, attendance_records, threshold)

        elif choice == "5":
            # 5 will remove students, deleting them from the tracker and the file
            remove_student(students, attendance_records)

        elif choice == "6":
            # inputting option 6 will save and exit the program
            # the function writes the updated students and attendance_records to the file (attendance_data.txt)
            save_students(students, attendance_records)
            print("Data saved. Exiting the program.")

            # the while loop will then break and exit the program.
            break

        # if user input is not a valid option, user is notified and the code will loop back, prompting user to input an option.
        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
