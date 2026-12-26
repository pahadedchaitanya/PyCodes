import pandas as pd
import sqlite3 as sql

con = sql.connect(
    "E:\\CP Vault\\SIMULATIONS AND CREATIONS\\8.SQL\\SQLlite\\DBs\\University.sqlite"
)
cursor = con.cursor()

query1 = '''
DROP TABLE IF EXISTS User;
DROP TABLE IF EXISTS Course;
DROP TABLE IF EXISTS Member;

DELETE FROM sqlite_sequence;
'''
cursor.executescript(query1)

query2 = '''
CREATE TABLE User (
    id INTEGER NOT NULL PRIMARY KEY AUTOINCREMENT UNIQUE,
    name TEXT,
    email TEXT UNIQUE
);
CREATE TABLE Course (
    id INTEGER NOT NULL PRIMARY KEY AUTOINCREMENT UNIQUE,
    title TEXT UNIQUE
);
CREATE TABLE Member (
    user_id INTEGER,
    course_id INTEGER,
    PRIMARY KEY (user_id, course_id)
);
'''
cursor.executescript(query2)

df = pd.read_csv("E:\\CP Vault\\Buffer\\Datasets\\Course.csv")
for index, row in df.iterrows():
    name = row["Name"]
    email = row["Email"]
    course = row["Course"]
    if pd.isna(name) or pd.isna(email) or pd.isna(course):
        continue
    cursor.execute(
        '''
        SELECT id FROM User
        WHERE email = ?
        ''',
        (email,)
    )

    row1 = cursor.fetchone()
    if row1 is None:
        cursor.execute(
            '''
            INSERT INTO User(name, email)
            VALUES (?, ?)
            ''',
            (name, email)
        )
        user_id = cursor.lastrowid
    else:
        user_id = row1[0]
    cursor.execute(
        '''
        SELECT id FROM Course
        WHERE title = ?
        ''',
        (course,)
    )

    row2 = cursor.fetchone()
    if row2 is None:
        cursor.execute(
            '''
            INSERT INTO Course(title)
            VALUES (?)
            ''',
            (course,)
        )
        course_id = cursor.lastrowid
    else:
        course_id = row2[0]
    cursor.execute(
        '''
        INSERT OR IGNORE INTO Member(user_id, course_id)
        VALUES (?, ?)
        ''',
        (user_id, course_id)
    )
query3 = '''
SELECT User.name, Course.title
FROM User
JOIN Member
JOIN Course
ON User.id = Member.user_id
AND Course.id = Member.course_id
ORDER BY User.name,Course.title;
'''
for row in cursor.execute(query3):
    print(row)
con.commit()
cursor.close()
con.close()