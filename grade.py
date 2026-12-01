user_input = input("Enter student scores: ")
scores = [float(score) for score in user_input.split(",")]

for score in scores:

    if score >= 90:
        grade = "A"
    elif score >= 80:
        grade = "B"
    elif score >= 70:
        grade = "C"
    elif score >= 60:
        grade = "D"
    else:
        grade = "F"

    print(f"Score: {score:.1f} | Grade you achieved: {grade}")
