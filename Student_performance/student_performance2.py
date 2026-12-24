def main():
    marks = []

    n = int(input("Enter number of subjects: "))

    if n <= 0:
        print("Invalid number of subjects")
        return

    for i in range(n):
        mark = float(input(f"Enter marks for subject {i + 1}: "))

        if not 0 <= mark <= 100:
            print("Invalid marks")
            return

        marks.append(mark)

    analyze(marks)


def analyze(marks):
    total = sum(marks)
    average = total / len(marks)

    print("\n--- Marks Analysis ---")
    print(f"Total Marks: {total}")
    print(f"Average Marks: {average:.2f}")
    print(f"Highest Marks: {max(marks)}")
    print(f"Lowest Marks: {min(marks)}")


main()