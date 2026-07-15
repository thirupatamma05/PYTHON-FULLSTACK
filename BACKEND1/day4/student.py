import pymysql

def getConnection():
    conn = pymysql.connect(
        host="localhost",
        user="root",
        password="root",
        database="task"
    )
    return conn

def insertData():
    print("Enter student details:")
    sid = int(input("Enter student id: "))
    sname = input("Enter student name: ")
    sbranch = input("Enter student branch: ")

    conn = getConnection()
    cmd = conn.cursor()

    cmd.execute(
        "INSERT INTO Student VALUES (%s, %s, %s)",
        (sid, sname, sbranch)
    )

    conn.commit()
    print("Data inserted successfully!")

    conn.close()

insertData()