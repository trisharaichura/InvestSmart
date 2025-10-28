import pymysql

def get_connection():
    return pymysql.connect(
        host='localhost',
        user='root',
        password='',
        database='finance_website',
        cursorclass=pymysql.cursors.DictCursor
    )
