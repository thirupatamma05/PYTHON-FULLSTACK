import pymysql

def getConnection():
    return pymysql.connect(
        host="localhost",
        user="root",
        password="your_password", # change this
        database="your_database" # change this
    )

def readDATA():
    conn = getConnection()
    cmd = conn.cursor()
    Query = "SELECT c_id, c_name, c_accno, c_balance FROM CUSTOMERS;"
    cmd.execute(Query)
    result = cmd.fetchall()
    print("Customers Data: \n")
    for row in result:
        print(row)
    conn.close() # commit not needed for SELECT

readDATA()
