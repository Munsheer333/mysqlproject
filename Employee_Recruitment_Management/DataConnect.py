import mysql.connector
mydb = mysql.connector.connect(host="localhost",user="root",passwd="meena123",database="recruitment")
mycursor = mydb.cursor()