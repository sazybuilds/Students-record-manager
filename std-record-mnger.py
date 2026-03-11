"""Student Record Manager (Self Evaluation)
Objective:
Build a small console application to practice Python fundamentals using a real-world scenario.
What you will build:
A menu-driven program to manage student records.
What to do:
Create a console menu that runs in a loop until the user exits.
Your program should support
Add a student record with name and marks
View all student records
Search a student by name
Update a student's marks
Delete a student record
Save records to a file
Load records automatically when the program starts
Handle invalid inputs gracefully
Rules:
Use Python only
Use a class-based approach
Use a list or dictionary for storage
Use file handling for persistence
Bonus challenges (optional):
Show average, highest, and lowest marks
Sort students by marks
Add basic validation for inputs
"""
import operator

RECORDS_FILE = "students_record.txt" 

class StudentRecords:
    def __init__(self):
        self.records: dict = self.load_records()

    def load_records(self):
        student_rec: dict = {}
        try:
            with open(RECORDS_FILE, "r") as f:
                for line in f:
                    parts = line.strip().split(",")
                    if len(parts) == 2:
                        name: str = parts[0].strip()
                        marks: float = float(parts[1].strip())
                        student_rec[name] = marks
        except FileNotFoundError:
            pass
        return student_rec


    def save_records(self):
        with open(RECORDS_FILE, "w") as f:
            for name, mark in self.records.items():
                f.write(f"{name}, {mark}\n")

    def add_student(self):
        while True:
            try:
                student_name = input("Enter student name: ")
                student_marks = input("Enter student marks: ")
                if student_name not in self.records:
                    self.records[student_name] = float(student_marks)
                    print(f"Name and marks {student_name}, {student_marks} added")
                else:
                    print(f"Student with name: {student_name} already exists")
                break
            except ValueError:
                print("Enter Valid details for a name and marks")

    def search_student(self):
        while True:
            name: str = input("Enter students name to search: ")
            if name in self.records:
                print(f"{name} -> {self.records[name]}")
                break
            else:
                print(f"Student {name} not found.")

    def update_student_marks(self):
        while True:
            try:
                name = input("Enter students name to be updated: ")
                new_mark = float(input(f"Enter new mark value for {name}: "))
                old_marks = self.records[name]
                self.records[name] = new_mark
                print(f"{old_marks} -> {new_mark}")
                break
            except KeyError:
                print(f"Student {name} was not found. Try a student that is in the records")
            except ValueError:
                print("Enter Valid details for a name and marks")
            
    

    def delete_student_record(self):
        while True:
            try:
                name = input("Enter students name to be deleted: ")
                print(f"Student {name}'s record would be deleted")
                del self.records[name]
                print("Deleted!!")
                break
            except KeyError:
                    print(f"Student {name} was not found. Try a student that is in the records")




    def show_records(self):
        if not self.records:
            print("No Students have been recorded  yet")
            return
        print("\nStudents Recorded:-----")
        for name, marks in self.records.items():
            print(f"{name} -> {marks}")

    
    def display_menu(self):
        print("\nStudents Record Manager----")
        print("1. Add student")
        print("2. View all student records")
        print("3. Search Student by name")
        print("4. Update a student's marks")
        print("5. Delete a student record")
        print("6. Exit")
        print("7. Calculate average")
        print("8. Show highest marks")
        print("9. Show lowest marks")
        print("10. Sort student by marks")

    def find_average(self):
        if not self.records:
            print(f"No records to calculate average")
            return
        # sum:float = 0.0
        # average: float = 0.0
        # num_students : int = 0
        # for name, mark in self.records.items():
        #     num_students+=1
        #     sum+= mark
        # average = sum / num_students
        average: float = sum(self.records.values()) / len(self.records)
        print(f"The average of scores is: {average}")
    
    def find_highest_marks(self):
        if not self.records:
            print(f"No records to calculate highest marks")
            return
        highest: float = float('-inf')
        student_name : str = ""
        for name, mark in self.records.items():
            if mark > highest:
                highest = mark
                student_name = name
        print(f"\nStudent {student_name} with marks {highest} has the highest marks!!")
    
    def find_lowest_marks(self):
        if not self.records:
            print(f"No records to calculate lowest marks")
            return
        lowest: float = float('inf')
        student_name : str = ""
        for name, mark in self.records.items():
            if mark < lowest:
                lowest = mark
                student_name = name
        print(f"Student {student_name} with marks {lowest} has the lowest marks!!")
    
    def sort_students_by_marks(self):
        sorted_items = sorted(self.records.items(), key=operator.itemgetter(1))
        sorted_dict = {k: v for k, v in sorted_items}
        self.records = sorted_dict
        for name, marks in self.records.items():
            print(f"{name} -> {marks}")





def main():
    student_record = StudentRecords()
    while True:
        student_record.display_menu()
        choice = input("Enter your choice: ")

        if choice == "1":
            student_record.add_student()
        elif choice == "2":
            student_record.show_records()
        elif choice == "3":
            student_record.search_student()
        elif choice == "4":
            student_record.update_student_marks()
        elif choice == "5":
            student_record.delete_student_record()
        elif choice == "6":
            student_record.save_records()
            break
        elif choice == "7":
            student_record.find_average()
        elif choice == "8":
            student_record.find_highest_marks()
        elif choice == "9":
            student_record.find_lowest_marks()
        elif choice == "10":
            student_record.sort_students_by_marks()
        else:
            print("Invalid Choice. Try again")


        

if __name__ == "__main__":
    main()