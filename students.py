import sqlite3
# Database ile elaqe yaradiriq
conn = sqlite3.connect('school.db')
cursor = conn.cursor()

# table yaradiriq
cursor.execute("""
CREATE TABLE IF NOT EXISTS students(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    age INTEGER
)
""")
conn.commit()
try:
    cursor.execute("ALTER TABLE students ADD COLUMN school INTEGER")
except:
    pass
conn.commit()
try:
    cursor.execute("ALTER TABLE students ADD COLUMN score INTEGER")
except:
    pass
conn.commit()
try:
    cursor.execute("ALTER TABLE students ADD COLUMN city TEXT")
except:
    pass
conn.commit()

# functions yaratmaq
def add_student():
    name = input("Shagirdin adini yaz: ").strip().capitalize()
    age=int(input("Shagirdin yashini yaz: "))
    school=int(input("Shagirdin school yaz: "))
    score=int(input("Shagirdin score yaz: "))
    city=input("Shagirdin city yaz: ")

    cursor.execute(
        "INSERT INTO students (name, age,school,score,city) VALUES (?, ?,?,?,?)",
        (name, age,school,score,city)
    )

    conn.commit()
    print("Eziz user, shagird elave olundu!")

def show_student():
    cursor.execute("SELECT * FROM students")
    students = cursor.fetchall()

    if not students:
        print("Shagird hele yoxdur")
    else:
        print("--SHAGIRDLER--")
        for s in students:
            print("ID:", s[0])
            print("Name:", s[1])
            print("Age:", s[2])
            print("School:", s[3])
            print("Score:", s[4])
            print("city:", s[5])

def search_student():
    name=input("Axtarilan adi yaz: ").capitalize()

    cursor.execute("SELECT * FROM students WHERE name = ?", (name,))
    result = cursor.fetchall()
    if result !=[]:
        for s in result:
            print("Tapildi - AD: ", s[1], "AGE: ", s[2],"SCHOOL: ", s[3],"SCORE: ", s[4],"CITY: ", s[5])
    else:
        print("Shagird tapilmadi:( ")

def delete_student():
    cursor.execute("select * from students")
    students = cursor.fetchall()
    if not students :
        print("Shagird hele yoxdur")
        return
    print("1. id ile silmek.")
    print("2. ad ile silmek")
    choice=input("secin:")
    if choice == "1":
        try:
            sil = int(input("Silmek istediyin ID-ni yaz: "))
        except ValueError:
            print("ID reqem olmalidir!")
            return

        cursor.execute("DELETE FROM students WHERE id = ?", (sil,))
        students = cursor.fetchall()
        conn.commit()
        print("Emeliyyat tamamlandi")
    elif choice == "2":
        sil=(input("Silmek istediyin adini yaz: "))
        if not sil.isalpha():
            print("Adda regem olmur")
        cursor.execute("DELETE FROM students WHERE name = ?", (sil,))
        students = cursor.fetchall()
        conn.commit()
        print("Emeliyyat tamamlandi")

def update_student():
    id = int(input("id ni daxil et"))
    cursor.execute("select * from students where id = ?", (id,))
    students = cursor.fetchone()
    if students is None:
        print("tapilmadi")
        return
    print("tapildi", students[1])
    print("1. ad")
    print("2. yas")
    print("3. school")
    print("4. score")
    print("5. city")
    choice=input("sechim:")
    if choice == "1":
        newname= input("yazin:")
        cursor.execute("UPDATE students SET name = ? WHERE id = ?", (newname, id))
    elif choice == "2":
        newage=int(input("yazin:"))
        cursor.execute("UPDATE students SET age = ? WHERE id = ?", (newage, id))
    elif choice == "3":
        newschool=int(input("yazin:"))
        cursor.execute("UPDATE students SET school = ? WHERE id = ?", (newschool, id))
    elif choice == "4":
        newscore=int(input("yazin:"))
        cursor.execute("UPDATE students SET score = ? WHERE id = ?", (newscore, id))
    elif choice == "5":
        newcity=input("yazin:")
        cursor.execute("UPdate students SET city = ? WHERE id = ?", (newcity, id))
    conn.commit()
    print("olundu")
def oldest_students():
    cursor.execute("SELECT * FROM students ORDER BY age DESC limit 5")
    students = cursor.fetchall()
    if not students:
        print("Shagird hele yoxdur")
        return
    for i in students:
        print("ID:", i[0], "\nName:", i[1], "\nAge:", i[2],"\nSchool:", i[3],"\nScore:", i[4],"\nCity:", i[5])

def clear_database():
    cursor.execute("SELECT * FROM students")
    students = cursor.fetchall()
    print("To delete students write 1")
    choice=input("sechim:")
    if choice == "1":
        cursor.execute("DELETE FROM students")
        conn.commit()
        print("Emeliyyat tamamlandi")
    else:
        print("Yalnish sechim")









while True:
    print("---STUDENT SYSTEM---")
    print("1. Add Student")
    print("2. Show Student")
    print("3. Exit")
    print("4. Search Student")
    print("5. Delete Student")
    print("6. Update")
    print("7. Oldest")
    print("8. Clear")
    choice=input("Sechim edin:")
    if choice == "1":
        add_student()
    elif choice == "6":
        update_student()
    elif choice == "2":
        show_student()
    elif choice == "8":
        clear_database()
    elif choice == "4":
        search_student()
    elif choice=="5" :
        delete_student()
    elif choice=="7":
        oldest_students()
    elif choice == "3":
        print("Exit")
        break
    else:
        print("Yalnish sechim")