import sqlite3

DB_NAME = 'MoviesIMDB.db'

def init_db():
    conn =  sqlite3.connect(DB_NAME)
    conn.commit()
    conn.close()

init_db()

def create_table():
    query = ''' CREATE TABLE IF NOT EXISTS Movies
    (id INTEGER PRIMARY KEY AUTOINCREMENT,
    movie_name TEXT,
    country TEXT,
    year INTEGER, 
    imdb_rate REAL
    )
            '''
    conn = sqlite3.connect(DB_NAME)
    cursor =  conn.cursor()
    cursor.execute(query)
    conn.commit()  # this command is essential for save changes in db
    conn.close()

create_table()

def insert_record(movie_name, country, year, imdb_rate):
    query = ''' INSERT INTO Movies(movie_name, country, year, imdb_rate)
        VALUES(?,?,?,?)
        '''
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute(query, (movie_name, country, year, imdb_rate))
    conn.commit()
    conn.close()

#-----------------------------------------------
# insert_record('Fight Club', 'USA', 1990, 8.3)
# insert_record('City Of God', 'BRZ', 2005, 7.8)
def select_all_records():
    query = 'SELECT * FROM Movies ' # * reference to column table
    conn =  sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    result = cursor.execute(query).fetchall()
    conn.close()
    return result
    

#--------------------------------------
#print(select_all_records())

def select_record_byID(id):
    query = 'SELECT * FROM Movies WHERE id=?' # * reference to column table
    conn =  sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    result = cursor.execute(query, (id,)).fetchone()
    conn.close()
    return result

#print(select_record_byID(2))
#تمرین
def select_record_by_MovieName(movie_name):
    query = 'SELECT * FROM Movies WHERE movie_name=?' # * reference to column table
    conn =  sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    result = cursor.execute(query, (movie_name,)).fetchone()
    conn.close()
    return result
#print(select_record_by_MovieName('City Of God'))
#------------------------------

# def update_record_by_id(id, imdb_rate):
#     query = 'UPDATE Movies SET imdb_rate= ? WHERE id= ?'
#     conn = sqlite3.connect(DB_NAME)
#     cursor = conn.cursor()
#     cursor.execute(query, (imdb_rate, id))
#     conn.commit()
#     conn.close()
#نمرین
def update_record_by_Movie_Name(movie_name, imdb_rate):
    query = 'UPDATE Movies SET imdb_rate= ? WHERE movie_name= ?'
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute(query, (imdb_rate, movie_name))
    conn.commit()
    conn.close()

#update_record_by_Movie_Name(5.7, 'City Of God')

# def delete_record_by_id(id):
#     query = 'DELETE FROM Movies WHERE id= ?'
#     conn = sqlite3.connect(DB_NAME)
#     cursor = conn.cursor()
#     cursor.execute(query, (id,))
#     conn.commit()
#     conn.close()

#تمرین
def delete_record_by_MovieName(movie_name):
    query = 'DELETE FROM Movies WHERE movie_name= ?'
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute(query, (movie_name,))
    conn.commit()
    conn.close()
#delete_record_by_MovieName('City Of God')

# update_record_by_id(3, 7.4)
