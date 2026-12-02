def grade_from_marks(marks):
    """নম্বর থেকে (গ্রেড, GPA) ফেরত দেয়"""
    if 80 <= marks <= 100:
        return "A+", 5.00
    elif 70 <= marks <= 79:
        return "A", 4.00
    elif 60 <= marks <= 69:
        return "A-", 3.50
    elif 50 <= marks <= 59:
        return "B", 3.00
    elif 40 <= marks <= 49:
        return "C", 2.00
    elif 33 <= marks <= 39:
        return "D", 1.00
    else:  # 0-32
        return "F", 0.00


def result_sheet():
    # কতজন শিক্ষার্থী
    while True:
        try:
            n = int(input("কতজন শিক্ষার্থী আছে? "))
            if n < 0:
                print("শিক্ষার্থীর সংখ্যা মাইনাস হতে পারে না, আবার লিখুন।")
                continue
            break
        except ValueError:
            print("সঠিক সংখ্যা লিখুন।")

    # ০ জন হলে crash না করে মেসেজ
    if n == 0:
        print("কোনো শিক্ষার্থী নেই")
        return

    students = []  # (name, marks, grade, gpa)

    # for loop দিয়ে ইনপুট
    for i in range(1, n + 1):
        print(f"\n--- শিক্ষার্থী {i} ---")
        name = input("নাম: ").strip()

        # নম্বর 0–100 এর মধ্যে না হলে while দিয়ে আবার জিজ্ঞেস
        while True:
            try:
                marks = float(input(f"{name}-এর নম্বর (০–১০০): "))
                if 0 <= marks <= 100:
                    break
                else:
                    print("নম্বর ০ থেকে ১০০ এর মধ্যে হতে হবে, আবার লিখুন।")
            except ValueError:
                print("সঠিক নম্বর লিখুন।")

        grade, gpa = grade_from_marks(marks)
        students.append((name, marks, grade, gpa))

    # ---- হিসাব ----
    total = 0
    highest = -1
    highest_name = ""
    lowest = 101
    lowest_name = ""
    pass_count = 0
    fail_count = 0
    a_plus_count = 0

    for name, marks, grade, gpa in students:
        total += marks

        if marks > highest:
            highest = marks
            highest_name = name
        if marks < lowest:
            lowest = marks
            lowest_name = name

        if grade == "F":
            fail_count += 1
        else:
            pass_count += 1

        if grade == "A+":
            a_plus_count += 1

    average = total / len(students)

    # ---- প্রিন্ট টেবিল ----
    print("\n" + "=" * 55)
    print("               📊 স্কুলের রেজাল্ট শিট 📊")
    print("=" * 55)
    print(f"{'নাম':<12}{'নম্বর':<10}{'গ্রেড':<10}{'GPA':<8}")
    print("-" * 55)
    for name, marks, grade, gpa in students:
        print(f"{name:<12}{marks:<10g}{grade:<10}{gpa:<8.2f}")
    print("=" * 55)

    # ---- সারসংক্ষেপ ----
    print("\n📌 সারসংক্ষেপ:")
    print(f"  ক্লাসের গড় নম্বর : {average:.2f}")
    print(f"  সর্বোচ্চ নম্বর    : {highest_name} ({highest:g})")
    print(f"  সর্বনিম্ন নম্বর   : {lowest_name} ({lowest:g})")  # বোনাস
    print(f"  পাস              : {pass_count} জন")
    print(f"  ফেল              : {fail_count} জন")
    print(f"  A+ পেয়েছে        : {a_plus_count} জন")
    print("=" * 55)


# প্রোগ্রাম চালানো
if __name__ == "__main__":
    result_sheet()