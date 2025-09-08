def calc_average(numbers):
    if not numbers:
        return 0
    return sum(numbers) / len(numbers)

def calc_student_average(name,scores):
    student_average = calc_average(scores)
    return f"{name}'s average score is {student_average:.2f}"


def main():
    students_scores = {
        "Alice": [85, 90, 78],
        "Bob": [88, 92, 95],
        "Charlie": [70, 75, 80]
    }
    
    for student, scores in students_scores.items():
        print(calc_student_average(student, scores))
        
        
if __name__ == "__main__":
    main()