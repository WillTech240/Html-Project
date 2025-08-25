from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib import colors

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
    # Get student details
    student_name = input("Enter your name: ")
    semester = input("Enter semester (1 or 2): ")

    total_points = 0
    total_credits = 0
    course_records = []   # store each course details
    
    courses = int(input("Enter the number of course(s): "))
    for i in range(courses):
        print(f"\nCourse {i+1}:")
        score = float(input("Enter the score for course: "))
        creditHours = float(input("Enter your credit hours here: "))
        
        grade, grade_point = get_grade(score)
        
        if grade_point is None:
            print("Invalid score entered, skipping...")
            continue
        
        # accumulate totals
        total_points += grade_point * creditHours
        total_credits += creditHours
        
        # store record
        course_records.append([
            str(i + 1),
            str(score),
            str(creditHours),
            grade,
            str(grade_point),
            f"{grade_point * creditHours:.2f}"
        ])
    
    # Check credits
    if total_credits == 0:
        print("Invalid input: no credits")
        return None
    else:
        total_cgpa = total_points / total_credits
        classification = classify_cgpa(total_cgpa)
        
        # ---- Save PDF ----
        filename = f"{student_name}_Semester{semester}_Results.pdf"
        doc = SimpleDocTemplate(filename, pagesize=letter)
        styles = getSampleStyleSheet()
        elements = []

        # Title
        elements.append(Paragraph(f"Student Name: {student_name}", styles['Title']))
        elements.append(Paragraph(f"Semester: {semester}", styles['Normal']))
        elements.append(Spacer(1, 12))

        # Table data
        data = [["Course", "Score", "Credit Hours", "Grade", "Grade Pt", "Weighted GP"]] + course_records
        table = Table(data, hAlign="LEFT")
        table.setStyle(TableStyle([
            ('BACKGROUND', (0,0), (-1,0), colors.grey),
            ('TEXTCOLOR',(0,0),(-1,0),colors.whitesmoke),
            ('ALIGN',(0,0),(-1,-1),'CENTER'),
            ('FONTNAME', (0,0), (-1,0), 'Helvetica-Bold'),
            ('BOTTOMPADDING', (0,0), (-1,0), 10),
            ('BACKGROUND',(0,1),(-1,-1),colors.beige),
            ('GRID', (0,0), (-1,-1), 1, colors.black),
        ]))
        elements.append(table)

        elements.append(Spacer(1, 12))
        elements.append(Paragraph(f"Total Credits: {total_credits}", styles['Normal']))
        elements.append(Paragraph(f"CGPA: {total_cgpa:.2f}", styles['Normal']))
        elements.append(Paragraph(f"Classification: {classification}", styles['Normal']))

        doc.build(elements)
        print(f"\nResults saved as {filename}")

        return total_cgpa, classification


# Run program
calculate_grade()
