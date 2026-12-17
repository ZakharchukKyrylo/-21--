login1 = "paciuk1267"
password1 = "542347657"
list_grade1 = [8,7,5,10,3,12,6]

login2 = "fshk1488"
password2 = "428703412"
list_grade2 = [5,7,10,3,5,8,9]

login3 = "petruk5673"
password3 = "432748237"
list_grade3 = [6,9,2,5,11,2,7]

login4 = "kostyuk1234"
password4 = "846732452"
list_grade4 = [6,7,3,9,10,12,3]

current_grades = []

while True:
  my_login = input("введіть логін: ")
  my_password = input("введіть пароль: ")

  if my_login == login1 and my_password == password1:
    current_grades = list_grade1
  elif my_login == login2 and my_password == password2:
    current_grades = list_grade2
  elif my_login == login3 and my_password == password3:
    current_grades = list_grade3
  elif my_login == login4 and my_password == password4:
    current_grades = list_grade4

  if current_grades != []:
    print("Вхід виконано!")
    print("Ваші оцінки:", current_grades)
    break
  else:
    print("Неправильний логін або пароль!")

satisfactory_count = 0
unsatisfactory_count = 0

for grade in current_grades:
    if 5 <= grade <= 12:
        print(grade, "Задовільно")
        satisfactory_count += 1
    elif 1 <= grade <= 4:
        print(grade, "Незадовільно")
        unsatisfactory_count += 1

print()
print(f"Задовільні: {satisfactory_count}")
print(f"Незадовільні: {unsatisfactory_count}")
