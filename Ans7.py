students = {"Arti","Ashi","Saurav","Ashi","Saurav","Anshu"}
print(students)

students.add("Priya")
students.add("Vivek")

marks_dict={
    "Arti":68,
    "Saurav":97,
    "Ashi":60,
    "Vivek":45
}

for name, marks in marks_dict.items():

  if marks>=75:
    print("Distinction")
  elif marks >=60:
    print("Pass")
  else:
    print("Fail")

