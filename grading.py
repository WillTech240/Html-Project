def get_grade(score):
    if 85 <= score <= 100:
        return "A+", 5
    elif 80 <= score <= 84:
        return "A", 4.5
    elif 75 <= score <= 79:
        return "B+", 4.0
    elif 70 <= score <= 74:
        return "B", 3.5
    elif 65 <= score <= 69:
        return "C+", 3
    elif 60 <= score <= 64:
        return "C", 2.5
    elif 55 <= score <= 59:
        return "D+", 2
    elif 50 <= score <= 54:
        return "D", 1.5
    elif score < 50:
        return "F", 0
    else:
        return "Invalid", None


def classify_cgpa(cgpa):
    if cgpa >= 4.5:
        return "First Class"
    elif cgpa >= 3.5:
        return "Second Class Upper"
    elif cgpa >= 2.5:
        return "Second Class Lower"
    elif cgpa >= 2.0:
        return "Third Class"
    elif cgpa >= 1.0:
        return "Pass"
    else:
        return "Fail"


def calculate_grade():
    total_points = 0
    total_credits = 0
    course_records = []  
    
    userName = input("Enter your name here: ")
    courses = int(input("Enter the number of course(s): "))
    for i in range(courses):
        print(f"\nCourse {i+1}:")
        score = float(input("Enter the score for course: "))
        creditHours = float(input("Enter your credit hours here: "))
        
        grade, grade_point = get_grade(score)
        
        if grade_point is None:
            print("Invalid score entered, skipping...")
            continue
        
        #Creating Totals
        total_points += grade_point * creditHours
        total_credits += creditHours
        
        #Creating Table
        course_records.append({
            "Course": i + 1,
            "Score": score,
            "Credit Hours": creditHours,
            "Grade": grade,
            "Grade Point": grade_point
        })
    
    # Checking credits
    if total_credits == 0:
        print("Invalid input: no credits")
        return None
    else:
        total_cgpa = total_points / total_credits
        classification = classify_cgpa(total_cgpa)
        
        # printing table
        print(f"\n   {userName} Result ")
        print(f"{'Course':<8}{'Score':<8}{'Credit':<10}{'Grade':<8}{'Grade Point':<12}")
        print("-" * 46)
        for record in course_records:
            print(f"{record['Course']:<8}{record['Score']:<8}{record['Credit Hours']:<10}{record['Grade']:<8}{record['Grade Point']:<12}")
        
        # final results
        print("\nYour CGPA is: {:.2f}".format(total_cgpa))
        print("Classification:", classification)
        
        return total_cgpa, classification

calculate_grade()
