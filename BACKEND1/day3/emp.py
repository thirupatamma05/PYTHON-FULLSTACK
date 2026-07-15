import pymysql

conn = pymysql.connect(
    host="localhost",
    user="root",
    password="root",
    database="task"
)

cmd = conn.cursor()

cmd.execute("SELECT emp_id, emp_name, department FROM employees;")

result = cmd.fetchall()
for row in result:
    print(row)
conn.close()