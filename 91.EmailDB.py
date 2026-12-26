import sqlite3

# Connect to SQLite database
con = sqlite3.connect('91.emaildb.sqlite')
cur = con.cursor()

# Create table
cur.execute('DROP TABLE IF EXISTS Counts')

cur.execute('''
CREATE TABLE Counts (
    org TEXT,
    count INTEGER
)
''')

# Open mailbox file
fh = open("E:\\CP Vault\\Notes\\mbox.txt")

for line in fh:

    if not line.startswith('From: '):
        continue

    line = line.rstrip()

    words = line.split()

    email = words[1]

    domain = email.split('@')[1]

    # Check if organization already exists
    cur.execute('SELECT count FROM Counts WHERE org = ?', (domain,))

    row = cur.fetchone()

    if row is None:
        cur.execute('''
        INSERT INTO Counts (org, count)
        VALUES (?, 1)
        ''', (domain,))
    else:
        cur.execute('''
        UPDATE Counts
        SET count = count + 1
        WHERE org = ?
        ''', (domain,))

# Commit once at end (FASTER)
con.commit()

# Optional: show top organizations
sql = '''
SELECT org, count
FROM Counts
ORDER BY count DESC
LIMIT 10
'''

for row in cur.execute(sql):
    print(row)

cur.close()
