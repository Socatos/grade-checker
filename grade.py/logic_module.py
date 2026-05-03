def calculate_grade(score):
    if score >= 70:
        grade = 'A'
    elif score >= 60:
        grade = 'B'
    elif score >= 50:
        grade = 'C'
    elif score >= 45:
        grade = 'D'
    elif score >= 40:
        grade = 'E'
    else:
        grade = 'F'
    
    # Grace example (optional logic)
    grace = 5 if score < 40 else 0
    
    return grade, grace