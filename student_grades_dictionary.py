student_scores = {
    'Harry': 88,
    'Ron': 78,
    'Hermione': 95,
    'Draco': 75,
    'Neville': 60,
}

### Empty list to contain student grades
student_grades = {

}

### Looping over each key and value in student scores to add to student grades variable
for key in student_scores:
    ## Place key in student_grades
    ## Checking if value is outstanding
    if student_scores[key] > 90 and student_scores[key] <= 100:
        student_grades[key] = "Outstanding"
    ## Checking if value is exceeding expectations
    elif student_scores[key] > 80 and student_scores[key] <= 90:
        student_grades[key] = "Exceeds Expectations"
    ## Checking if value is acceptable
    elif student_scores[key] > 70 and student_scores[key] <= 80:
        student_grades[key] = "Acceptable"
    ## Checking if value is fail
    elif student_scores[key] <= 70:
        student_grades[key] = "Fail"

### Display student grades dictionary
print(student_grades)
