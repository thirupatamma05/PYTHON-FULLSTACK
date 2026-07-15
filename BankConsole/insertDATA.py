import pymysql

def getConnection():
    return pymysql.connect(
        host="localhost",
        user="root",
        password="your_password",
        database="your_database"
    )

def InsertData():
    print("Enter customer Data: ")
    cId = int(input("Enter Id: "))
    cName = input("Enter Name: ")
    cAccNo = int(input("Enter AccNumber: "))
    cPassword = "Test@123"
    cBalance = float(input("Enter Balance: "))

    conn = getConnection()
    cmd = conn.cursor()
    Query = "INSERT INTO CUSTOMERS VALUES(%s,%s,%s,%s,%s)"
    cmd.execute(Query, (cId, cName, cAccNo, cPassword, cBalance))
    print("Data Inserted successfullyyyyyyyy!!!!!!!!")
    conn.commit()
    conn.close()

InsertData()
