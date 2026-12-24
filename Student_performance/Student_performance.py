def analyze_marks(marks):
    average = sum(marks) / len(marks)

    print("Highest Marks:", max(marks))
    print("Lowest Marks:", min(marks))
    print(f"Average Marks: {average:.2f}")

    if average >= 75:
        print("Performance: Excellent")
    elif average >= 60:
        print("Performance: Good")
    elif average >= 40:
        print("Performance: Average")
    else:
        print("Performance: Needs Improvement")


marks = []

for i in range(5):
    mark = float(input(f"Enter marks for subject {i + 1}: "))
    marks.append(mark)

analyze_marks(marks)