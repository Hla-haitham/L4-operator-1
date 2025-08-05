print("Enter Marks Obtained in 4 Subjects: ")
math = int(input("maths :"))
english = int(input("english :"))
science = int(input("science :"))
IT = int(input("IT :"))


sum = math+english+science+IT
print("Percentage of math,english,science and IT")

perc = (sum/400)*100

print(end="Percentage Mark = ")
print(perc)