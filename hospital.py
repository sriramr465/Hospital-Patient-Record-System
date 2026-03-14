import mysql.connector

db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="hospital_db"
)

cursor = db.cursor()

def add_patient():
    name = input("Enter name: ")
    age = input("Enter age: ")
    disease = input("Enter disease: ")
    status = input("Enter status (Admitted/Discharged): ")

    sql = "INSERT INTO patients(name,age,disease,status) VALUES(%s,%s,%s,%s)"
    val = (name,age,disease,status)

    cursor.execute(sql,val)
    db.commit()
    print("Patient added successfully")

def view_patients():
    cursor.execute("SELECT * FROM patients")
    for i in cursor.fetchall():
        print(i)

def search_patient():
    name = input("Enter patient name: ")
    sql = "SELECT * FROM patients WHERE name=%s"
    cursor.execute(sql,(name,))
    print(cursor.fetchall())

def delete_patient():
    pid = input("Enter patient ID: ")
    sql = "DELETE FROM patients WHERE id=%s"
    cursor.execute(sql,(pid,))
    db.commit()
    print("Patient deleted")

def update_patient():
    pid = input("Enter patient ID: ")
    status = input("Enter new status: ")

    sql = "UPDATE patients SET status=%s WHERE id=%s"
    cursor.execute(sql,(status,pid))
    db.commit()
    print("Updated successfully")

while True:

    print("\nHospital Patient Record System")
    print("1 Add Patient")
    print("2 View Patients")
    print("3 Search Patient")
    print("4 Update Patient")
    print("5 Delete Patient")
    print("6 Exit")

    choice = input("Enter choice: ")

    if choice=="1":
        add_patient()
    elif choice=="2":
        view_patients()
    elif choice=="3":
        search_patient()
    elif choice=="4":
        update_patient()
    elif choice=="5":
        delete_patient()
    elif choice=="6":
        break
