"""
    virtual environment

    >> How to create it?
    python -m venv myenv
    or
    python3 -m venv myenv

    >> How to activate it?
    .\myenv\Scripts\activate

    >>Install MySQL connector
    pip install mysql-connector-python

    >> List all packages installed in virtual environment
    pip list 

    >> Generate a requirements.txt file
    pip freeze > requirements.txt

    >> Once, your project is done if you go to some other system. 
    You need not install every single library 
    pip install -r requiremnets.txt

"""

# Hence, we have successfully integrated mysql connector in our project 
import mysql.connector as db
print('Success... :) ')

# 1. Create connection
connection=db.connect(
    user='root',
    password='Ha@050805',
    host='127.0.0.1',
    database='db1'
)

print('[Success] Connection Created :) ')
print(connection, type(connection), id(connection))

# 2 Obtain cursor from connection
cursor=connection.cursor()

# 3. Execute SQL statement

# 3.1 Command to be executed from python Program
# sql = "insert into Visitor values(null,'John', '+91 99999 11111', 'Redwoos Shores', 'Fionna', 'Web dev', '2025-07-14')"
# sql = "insert into Visitor values(null,'Harry', '+91 99999 33333', 'Redwoos Shores', 'Ted', 'Supply Chain', '2025-07-14')"
# sql = "delete from visitor where serial_no=1"
sql = "Select * from visitor "

# 3.2 Execution
cursor.execute(sql)

# 3.3 Commit the transaction
# connection.commit()

rows=cursor.fetchall()
for row in rows:
    print(row)

print("SQL Query Executed :) ")

# 4 Close the connection
connection.close()
print("Connection Closed ")