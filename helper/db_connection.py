import pymysql

def get_db_connection():
    return pymysql.connect(
    host="localhost",
    user="root",
    password="t@mysql#5122",
    database="blog_db",
    cursorclass=pymysql.cursors.DictCursor
    ) 