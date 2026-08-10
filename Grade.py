marks=int(input("Enter the marks of student  :"))
if marks>=90 and marks<=100:
    grade="A"
elif marks>70 and marks<80:
    grade="B"
elif marks>60 and marks<70:
    grade="C"
elif marks>45 and marks<60:
    grade="D"
    
else:
    grade="Fail"
print(f"Grade of students :{grade}")
