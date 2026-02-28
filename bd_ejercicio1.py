import sqlite3

with sqlite3.connect("company.db") as db:
    cursor=db.cursor()
    cursor.execute("""DROP TABLE IF EXISTS employees""")
    cursor.execute("""CREATE TABLE IF NOT EXISTS employees(
    id integer primary key autoincrement,
    name text not null,
    dept text not null,
    salary integer);""")
    
    cursor.execute("""INSERT INTO employees (name, dept, salary)
    VALUES (?, ?, ?)""", ("Bob", "Sales", 25000)) 
    
    db.commit()
    
    newName = input("Enter name: ") 
    newDept = input("Enter department: ")
    newSalary = input("Enter salary: ")
    
    cursor.execute("""INSERT INTO employees ( name, dept, salary)
    VALUES (?,?,?)""",( newName, newDept, int(newSalary)))
    
    db.commit()
    
    cursor.execute ("SELECT * FROM employees")
    for x in cursor.fetchall() :
        print(x)
    db.commit()