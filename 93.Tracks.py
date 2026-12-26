import sqlite3
import csv

# Connect database
con = sqlite3.connect('93.trackdb.sqlite')
cur = con.cursor()

# Remove old tables
cur.executescript('''
DROP TABLE IF EXISTS Artist;
DROP TABLE IF EXISTS Genre;
DROP TABLE IF EXISTS Album;
DROP TABLE IF EXISTS Track;
''')

# Create tables
cur.executescript('''
CREATE TABLE Artist (
    id INTEGER NOT NULL PRIMARY KEY AUTOINCREMENT UNIQUE,
    name TEXT UNIQUE
);

CREATE TABLE Genre (
    id INTEGER NOT NULL PRIMARY KEY AUTOINCREMENT UNIQUE,
    name TEXT UNIQUE
);

CREATE TABLE Album (
    id INTEGER NOT NULL PRIMARY KEY AUTOINCREMENT UNIQUE,
    artist_id INTEGER,
    title TEXT UNIQUE
);

CREATE TABLE Track (
    id INTEGER NOT NULL PRIMARY KEY AUTOINCREMENT UNIQUE,
    title TEXT UNIQUE,
    album_id INTEGER,
    genre_id INTEGER,
    len INTEGER,
    rating INTEGER,
    count INTEGER
);
''')

# Open CSV file
fh = open('E:\\CP Vault\\Buffer\\Datasets\\Tracks.csv')

reader = csv.reader(fh)

# Skip header row
next(reader)

for line in reader:

    if len(line) < 7:
        continue

    title = line[0]
    artist = line[1]
    album = line[2]
    count = line[3]
    rating = line[4]
    length = line[5]
    genre = line[6]

    # Insert artist
    cur.execute('''
    INSERT OR IGNORE INTO Artist (name)
    VALUES (?)
    ''', (artist,))

    cur.execute('SELECT id FROM Artist WHERE name = ?', (artist,))
    artist_id = cur.fetchone()[0]

    # Insert genre
    cur.execute('''
    INSERT OR IGNORE INTO Genre (name)
    VALUES (?)
    ''', (genre,))

    cur.execute('SELECT id FROM Genre WHERE name = ?', (genre,))
    genre_id = cur.fetchone()[0]

    # Insert album
    cur.execute('''
    INSERT OR IGNORE INTO Album (title, artist_id)
    VALUES (?, ?)
    ''', (album, artist_id))

    cur.execute('SELECT id FROM Album WHERE title = ?', (album,))
    album_id = cur.fetchone()[0]

    # Insert track
    cur.execute('''
    INSERT OR REPLACE INTO Track
    (title, album_id, genre_id, len, rating, count)
    VALUES (?, ?, ?, ?, ?, ?)
    ''', (title, album_id, genre_id, length, rating, count))

# Commit changes
con.commit()

# Test query
sql = '''
SELECT Track.title, Artist.name, Album.title, Genre.name
FROM Track
JOIN Genre
JOIN Album
JOIN Artist
ON Track.genre_id = Genre.id
AND Track.album_id = Album.id
AND Album.artist_id = Artist.id
ORDER BY Artist.name
LIMIT 3
'''

for row in cur.execute(sql):
    print(row)

cur.close()
