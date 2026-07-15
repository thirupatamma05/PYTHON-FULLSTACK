import pymysql

def getConnection():
    return pymysql.connect(
        host="localhost",
        user="root",
        password="your_password", # change this
        database="your_database" # change this
    )

def deleteDATA():
    print("Enter customer Data: ")
    cId = int(input("Enter Id: "))

    conn = getConnection()
    cmd = conn.cursor()
    Query = "DELETE FROM CUSTOMERS WHERE c_id=%s"
    cmd.execute(Query, (cId,)) # note the comma for tuple
    print("Data Deleted successfullyyyyyy!!!!!!!!")
    conn.commit()
    conn.close()

deleteDATA()
