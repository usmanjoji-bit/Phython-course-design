# Save all student information
stu_info = []
# Print the function menu
def print_menu():
    print('=' * 30)
    print('Student Management System V10.0')
    print('1. Add Student Information')
    print('2. Delete Student Information')
    print('3. Edit Student Information')
    print('4. Query all student information')
    print('0. Exit the system')
    print('=' * 30)
# Add student information
def add_stu_info():
#Prompt for and retrieve the student's name
    new_name = input('Please enter the new students name:')
# Prompt the user to enter the student's gender
    new_sex = input('Please enter the new students gender:')
# Prompt the user to enter the student's phone number
    new_phone = input('Please enter the new student phone number:')
    new_info = dict()
    new_info['name'] = new_name
    new_info['sex'] = new_sex
    new_info['phone'] = new_phone
    stu_info.append(new_info)
    print("Added successfully!")
# Delete student information
def del_stu_info(student):
    del_num = int(input('Please enter the ID number to delete:')) - 1
    del student[del_num]
    print("Deleted successfully!")
# Modify Student Information
def modify_stu_info():
    if len(stu_info) != 0:
        stu_id = int(input('Please enter the student ID to modify:'))
        new_name = input('Please enter the student name to modify:')
        new_sex = input('Please enter the student gender: (M/F)')
        new_phone = input('Please enter the student phone number:')
        stu_info[stu_id - 1]['name'] = new_name
        stu_info[stu_id - 1]['sex'] = new_sex
        stu_info[stu_id - 1]['phone'] = new_phone
    else:
        print('The student information table is empty')
# Display all student information
def show_stu_info():
    print('Student information is as follows:')
    print('=' * 30)
    print('No.    Name    Gender    Phone Number')
    i = 1
    for tempInfo in stu_info:
        print("%d    %s    %s    %s" % (i, tempInfo['name'],
        tempInfo['sex'], tempInfo['phone']))
        i += 1
# Perform different functions in the main function
def main():
    while True:
        print_menu()      # Display the function menu
        key = input("Please enter the number corresponding to the function:")  # Get the number entered by the user
        if key == '1':    # Add student information
            add_stu_info()
        elif key == '2':  # Delete student information
            del_stu_info(stu_info)
        elif key == '3':  # Modify student information
            modify_stu_info()
        elif key == '4':  # Query all student information
            show_stu_info()
        elif key == '0':
            quit_confirm = input('Are you sure you want to quit? (Yes or No):').lower()
            if quit_confirm == 'yes':
                print("Thank you for using this program!")
                break  # Exit the loop
            elif quit_confirm == 'no':
                continue
            else:
                print('Invalid input!')
main()