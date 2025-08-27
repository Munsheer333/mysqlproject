# "Employee Recruitment Management System using Python & MySQL"

import DataConnect as dc

# ========== CREATE DATABASE IF NOT EXISTS ==========
dc.mycursor.execute("CREATE DATABASE IF NOT EXISTS recruitment")
dc.mycursor.execute("USE recruitment")

# ========== CREATE TABLES IF NOT EXISTS ==========

# Fresher Table
dc.mycursor.execute("""
CREATE TABLE IF NOT EXISTS fresher (
    id INT PRIMARY KEY,
    name VARCHAR(100),
    qualification VARCHAR(50),
    pom FLOAT,
    address VARCHAR(200),
    contact_no VARCHAR(15),
    status VARCHAR(20)
)
""")

# Experienced Table
dc.mycursor.execute("""
CREATE TABLE IF NOT EXISTS experienced (
    id INT PRIMARY KEY,
    name VARCHAR(100),
    qualification VARCHAR(50),
    pom FLOAT,
    address VARCHAR(200),
    contact_no VARCHAR(15),
    status VARCHAR(20),
    years_of_experience FLOAT,
    designation VARCHAR(50),
    salary FLOAT
)
""")

print("Database and Tables are ready.")

class Database:
    def Showdatabase(self):
        dc.mycursor.execute("show databases")
        for db in dc.mycursor:
            print(db[0])

    def Showtables(self):
        dc.mycursor.execute("Show tables")
        for table in dc.mycursor:
            print(table[0])

    def Descfresher(self):
        dc.mycursor.execute("Desc fresher")
        for col in dc.mycursor:
            print(col)

    def Descexperienced(self):
        dc.mycursor.execute("Desc experienced")
        for col in dc.mycursor:
            print(col)





# ==================FRESHER CLASS=========================
class Fresher:
    def setfresher(self):
        self.id = int(input("Enter the id: "))
        self.name = input("Enter the name: ").upper()
        self.qualification = input("Enter the qualification: ").upper()
        self.pom = float(input("Enter the pom: "))  # pom is percentage of marks
        self.address = input("Enter the address: ")
        self.contact_no = input("Enter the contact number: ")
        self.status = input("Enter the status selected/rejected/onhold: ").upper()

        sql = "INSERT INTO fresher(id,name,qualification,pom,address,contact_no,status) VALUES (%s, %s, %s, %s, %s, %s, %s)"
        values = (self.id, self.name, self.qualification, self.pom, self.address, self.contact_no, self.status)

        dc.mycursor.execute(sql, values)
        dc.mydb.commit()
        print("Fresher record inserted successfully")

    def getfresher(self):
        dc.mycursor.execute("SELECT *from fresher")
        for row in dc.mycursor:
            print(row)

    # ----------UPDATE FRESHER RECORDS-----------

    def updatefresher(self):
        id = int(input("Enter the fresher ID you want to update:"))
        print("\n what you want to update?: ")
        print("1. ID")
        print("2. Name")
        print("3. Qualification")
        print("4. pom")
        print("5. address")
        print("6. contact_no")
        print("7. status")

        choice = input("Enter the choice (1-7): ")

        if choice == "1":
            new_value = int(input("Enter the new ID: "))
            sql = "UPDATE fresher SET  id=%s WHERE id=%s"
        elif choice == "2":
            new_value = input("Enter the new Name: ").upper()
            sql = "UPDATE fresher SET name=%s WHERE id=%s"
        elif choice == "3":
            new_value = input("Enter the new Qualification: ").upper()
            sql = "UPDATE fresher SET qualification=%s WHERE id=%s"
        elif choice == "4":
            new_value = input("Enter the new pom: ")
            sql = "UPDATE fresher SET pom=%s WHERE id=%s"
        elif choice == "5":
            new_value = input("Enter the new address: ").upper()
            sql = "UPDATE fresher SET address=%s WHERE id=%s"
        elif choice == "6":
            new_value = input("Enter the new Contact Number: ")
            sql = "UPDATE fresher SET contact_no=%s WHERE id=%s"
        elif choice == "7":
            new_value = input("Enter the new status: ").upper()
            sql = "UPDATE fresher SET status=%s WHERE id=%s"
        else:
            print("Invalid choice")
            return
        dc.mycursor.execute(sql, (new_value, id))
        dc.mydb.commit()
        print("Fresher record updated successfully")

    # ------------DELETE FRESHER RECORDS---------

    def deletefresher(self):
        print("\n Delete the options: ")
        print("1. Delete by ID: ")
        print("2. Delete by Name: ")
        print("3. Delete by Qualification: ")
        print("4. Delete by status: ")
        print("5. Delete all records")
        print("6. Delete by multiple conditions (Qualification + pom<value) ")

        choice = input("Enter the choice(1-6): ")

        if choice == "1":
            id_val = input("Enter the ID to delete: ")
            sql = "DELETE from fresher WHERE id= %s "
            dc.mycursor.execute(sql, (id_val,))
        elif choice == "2":
            name = input("Enter the name to delete: ").upper()
            sql = "DELETE from fresher WHERE name= %s "
            dc.mycursor.execute(sql, (name,))
        elif choice == "3":
            qual = input("Enter the Qualification to delete: ").upper()
            sql = "DELETE from fresher WHERE qualification= %s "
            dc.mycursor.execute(sql, (qual,))
        elif choice == "4":
            status = input("Enter the status to delete: ").upper()
            sql = "DELETE from fresher WHERE status= %s "
            dc.mycursor.execute(sql, (status,))
        elif choice == "5":
            confirm = input("Are you sure to delete all fresher records(Y/N): ").upper()
            if confirm == "Y":
                dc.mycursor.execute("DELETE from fresher")
            else:
                print("Cancelled.")
                return
        elif choice == "6":
            qual = input("Enter the qualification: ").upper()
            pom = int(input("Delete where pom < : "))
            sql = "DELETE from fresher WHERE qualification=%s and pom < %s"
            dc.mycursor.execute(sql, (qual, pom,))

        else:
            print("Invalid Choice")
            return

        dc.mydb.commit()
        print("Fresher Records Deleted Successfully")

    # ------------SEARCH FRESHER----------------
    def searchfresher(self):
        print("\nSearch fresher by: ")
        print("1. ID")
        print("2. Name")
        print("3. Qualification")
        print("4. Show All")
        choice = input("Enter the choice(1-4): ")

        if choice == "1":
            ser = int(input("Enter the fresher ID: "))
            sql = "SELECT *from fresher WHERE ID= %s "
            values = (ser,)

        elif choice == "2":
            name = input("Enter the fresher Name: ").upper()
            sql = "SELECT *from fresher WHERE name= %s "
            values = (name,)

        elif choice == "3":
            qual = input("Enter the fresher Qualification:").upper()
            sql = "SELECT * from fresher WHERE qualification= %s "
            values = (qual,)

        elif choice == "4":
            sql = "SELECT *from fresher"
            values = None

        else:
            print("Invalid choice")
            return
        if values:
            dc.mycursor.execute(sql, values)
        else:
            dc.mycursor.execute(sql)

        results = dc.mycursor.fetchall()
        for row in results:
            print(row)


# ====================EXPERIENCED CLASS=========================

class Experienced:
    def setExperienced(self):
        self.id = int(input("Enter the Experienced ID: "))
        self.name = input("Enter the Name: ").upper()
        self.qualification = input("Enter the Qualification: ").upper()
        self.pom = float(input("Enter the pom: "))
        self.address = input("Enter the address: ").upper()
        self.contact_no = input("Enter the Number: ")
        self.status = input("Enter the status selected/rejected/onhold: ").upper()
        self.years_of_experience = float(input("Enter the Number of years of Exp: "))
        self.designation = input("Enter the Designation: ").upper()
        self.salary = float(input("Enter the previous/current salary: "))

        sql = "INSERT into experienced (id,name,qualification,pom,address,contact_no,status,years_of_experience,designation,salary) values(%s, %s, %s, %s, %s, %s, %s, %s, %s, %s) "
        values = (self.id, self.name, self.qualification, self.pom, self.address, self.contact_no, self.status,
                  self.years_of_experience, self.designation, self.salary)

        dc.mycursor.execute(sql, values)
        dc.mydb.commit()
        print("Experienced records inserted")

    def getexperienced(self):
        dc.mycursor.execute("SELECT *from experienced")
        for row in dc.mycursor:
            print(row)

    def updateexperienced(self):
        id = int(input("Enter the experienced id to update: "))

        print("1. ID")
        print("2. Name")
        print("3. Qualification")
        print("4. pom")
        print("5. address")
        print("6. contact number")
        print("7. status")
        print("8. years of exp")
        print("9. designation")
        print("10. salary")

        choice = input("Enter the number you want to update(1-10): ")

        if choice == "1":
            new_val = int(input("Enter the exp ID to update: "))
            sql = "UPDATE experienced SET id=%s WHERE id=%s"

        elif choice == "2":
            new_val = input("Enter the name to update: ").upper()
            sql = "UPDATE experienced SET name=%s WHERE id=%s"

        elif choice == "3":
            new_val = input("Enter the qualification to update: ").upper()
            sql = "UPDATE experienced SET qualification=%s WHERE id= %s"

        elif choice == "4":
            new_val = input("Enter the pom to update: ")
            sql = "UPDATE experienced SET pom=%s WHERE id= %s"
        elif choice == "5":
            new_val = input("Enter the address to update: ").upper()
            sql = "UPDATE experienced SET address=%s WHERE id= %s"

        elif choice == "6":
            new_val = input("Enter the contact number to update: ")
            sql = "UPDATE experienced SET contact_no=%s WHERE id= %s"

        elif choice == "7":
            new_val = input("Enter the status to update: ").upper()
            sql = "UPDATE experienced SET status=%s WHERE id= %s"

        elif choice == "8":
            new_val = input("Enter the years of exp to update: ")
            sql = "UPDATE experienced SET years_of_experience=%s WHERE id= %s"

        elif choice == "9":
            new_val = input("Enter the designation to update: ").upper()
            sql = "UPDATE experienced SET designation=%s WHERE id= %s "

        elif choice == "10":
            new_val = input("Enter the salary to update: ")
            sql = "UPDATE experienced SET salary=%s WHERE id= %s "

        else:
            print("Invalid Choice")
            return

        dc.mycursor.execute(sql, (new_val, id))
        dc.mydb.commit()
        print("Experienced record updated successfully.")

    def deleteexperienced(self):
        print("\n Delete options for experienced")

        print("1. Delete by ID")
        print("2. Delete by Name")
        print("3. Delete by Qualification")
        print("4. Delete by pom")
        print("5. Delete by address")
        print("6. Delete by contact number")
        print("7. Delete by status")
        print("8. Delete by years of exp")
        print("9. Delete by Designation")
        print("10. Delete by salary")
        print("11. Delete all records")
        print("12. Delete by multiple conditions (Designation + salary<value)")

        choice = input("Enter the choice: ")

        if choice == "1":
            del_val = int(input("Enter the ID to delete: "))
            sql = "DELETE from experienced WHERE id= %s "
            dc.mycursor.execute(sql, (del_val,))

        elif choice == "2":
            name = input("Enter the Name to delete: ").upper()
            sql = "DELETE from experienced WHERE name= %s "
            dc.mycursor.execute(sql, (name,))

        elif choice == "3":
            qual = input("Enter the Qualification to delete: ").upper()
            sql = "DELETE from experienced WHERE qualification= %s "
            dc.mycursor.execute(sql, (qual,))

        elif choice == "4":
            pom = input("Enter the pom to delete: ")
            sql = "DELETE from experienced WHERE pom= %s "
            dc.mycursor.execute(sql, (pom,))

        elif choice == "5":
            address = input("Enter the address to delete: ").upper()
            sql = "DELETE from experienced WHERE address= %s "
            dc.mycursor.execute(sql, (address,))

        elif choice == "6":
            cnum = input("Enter the contact number to delete: ")
            sql = "DELETE from experienced WHERE contact_no= %s"
            dc.mycursor.execute(sql, (cnum,))

        elif choice == "7":
            status = input("Enter the status to delete: ").upper()
            sql = "DELETE from experienced WHERE status= %s "
            dc.mycursor.execute(sql, (status,))

        elif choice == "8":
            yoe = input("Enter the years of experience to delete: ")
            sql = "DELETE from experienced WHERE years_of_experience= %s "
            dc.mycursor.execute(sql, (yoe,))

        elif choice == "9":
            desig = input("Enter the designation to delete: ").upper()
            sql = "DELETE from experienced WHERE designation= %s "
            dc.mycursor.execute(sql, (desig,))

        elif choice == "10":
            sal = input("Enter the salary to delete: ")
            sql = "DELETE from experienced WHERE salary= %s "
            dc.mycursor.execute(sql, (sal,))

        elif choice == "11":
            confirm = input("Are you sure to delete all records(Y/N) ").upper()
            if confirm == "Y":
                dc.mycursor.execute("DELETE from experienced")
            else:
                print("cancelled")
                return

        elif choice == "12":
            desi = input("Enter the designation: ").upper()
            salry = float(input("Enter the salary: "))
            sql = "DELETE from experienced WHERE designation= %s AND salary < %s"
            dc.mycursor.execute(sql, (desi, salry,))

        else:
            print("Invalid choice: ")
            return

        dc.mydb.commit()
        print("Experienced records deleted")

    def searchexperienced(self):
        print("\nSearch experienced by:")
        print("1. ID")
        print("2. Name")
        print("3. Qualification")
        print("4. Show All")
        choice = input("Enter the choice(1-4): ")

        if choice == "1":
            idv = int(input("Enter the Id to search: "))
            sql = "Select *from experienced WHERE id= %s"
            values = (idv,)

        elif choice == "2":
            nam = input("Enter the name to search: ").upper()
            sql = "SELECT *from experienced WHERE name= %s"
            values = (nam,)

        elif choice == "3":
            quali = input("Enter the qualification to search: ").upper()
            sql = "SELECT * from experienced WHERE qualification= %s "
            values = (quali,)

        elif choice == "4":
            sql = "SELECT *from experienced"
            values = None

        else:
            print("Invalid choice")
            return
        if values:
            dc.mycursor.execute(sql, values)

        else:
            dc.mycursor.execute(sql)

        results = dc.mycursor.fetchall()
        if results:
            for row in results:
                print(row)
        else:
            print("No Records found")


# ===================MAIN MENU=======================

while True:
    print("\n======MAIN MENU========")
    print("1. Add Fresher")
    print("2. Show Fresher")
    print("3. Update Fresher")
    print("4. Delete Fresher")
    print("5. Search Fresher")
    print("6. Add Experienced")
    print("7. Show Experienced")
    print("8. Update Experienced")
    print("9. Delete Experienced")
    print("10. Search Experienced")
    print("11. Show Database")
    print("12. Show Tables")
    print("13. Describe freshers")
    print("14. Describe Experienced")
    print("15. Exit")

    choice = input("Enter your choice:")

    if choice == "1":
        f = Fresher()
        f.setfresher()
    elif choice == "2":
        f = Fresher()
        f.getfresher()
    elif choice == "3":
        f = Fresher()
        f.updatefresher()
    elif choice == "4":
        f = Fresher()
        f.deletefresher()
    elif choice == "5":
        f = Fresher()
        f.searchfresher()
    elif choice == "6":
        e = Experienced()
        e.setExperienced()
    elif choice == "7":
        e = Experienced()
        e.getexperienced()
    elif choice == "8":
        e = Experienced()
        e.updateexperienced()
    elif choice == "9":
        e = Experienced()
        e.deleteexperienced()
    elif choice == "10":
        e = Experienced()
        e.searchexperienced()
    elif choice == "11":
        d = Database()
        d.Showdatabase()
    elif choice == "12":
        d = Database()
        d.Showtables()
    elif choice == "13":
        d = Database()
        d.Descfresher()
    elif choice == "14":
        d = Database()
        d.Descexperienced()
    elif choice == "15":
        print("Exiting")
        break
    else:
        print("Invalid choice, please try again.")




























