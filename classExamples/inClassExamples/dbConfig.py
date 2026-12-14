import mysql.connector
import os

def create_conn():
    conn = mysql.connector.connect(
        # host='128.198.162.191',
        host='localhost',
        user = 'infs3070',
        password = 'pydev',
        database = 'INFS3070'
    )

    return conn