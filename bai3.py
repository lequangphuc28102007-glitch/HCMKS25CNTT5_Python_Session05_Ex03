branch_count = int(input("nhập số lượng chi nhánh: "))
class_count = int(input("hãy nhập số lượng lớp học của mỗi chi nhánh: "))

result =""
for branch in range(1, branch_count +1):
    total_student = 0

    print(f"\n chi nhánh {branch}")
    

    for classroom in range(1, class_count + 1 ):
        student_count = int(input("hãy nhập số lượng học viên mỗi lớp: "))
        total_student += student_count
    result = result + f"Chi nhánh {branch}: {total_student} học viên\n"
        

print(result)