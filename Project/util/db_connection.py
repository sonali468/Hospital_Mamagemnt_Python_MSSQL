import mysql.connector

class DBConnection:
    conn = None

    @staticmethod
    def get_connection():
        DBConnection.conn =  mysql.connector.connect(
            host='localhost',
            user='root',
            password='1234',
            database='hospital'
        )
        return DBConnection.conn
    
    @staticmethod
    def close_connected():
        if DBConnection is not None:
            DBConnection.conn.close()
            DBConnection.conn = None



# import pyodbc

# class DBConnection:
#     conn = None

#     @staticmethod
#     def get_connection():
#         if DBConnection.conn is None:
#             try:
#                 DBConnection.conn = pyodbc.connect(
#                     'DRIVER={ODBC Driver 17 for Server};'
#                     'SERVER=localhost,1433;'
#                     'DATABASE=appdb;'
#                     'UID=sa;'
#                     'PWD=examlyMssql@123;'
#                 )
#                 print("Database connected")
#             except Exception as e:
#                 print("Connection failed: ", e)
#         return DBConnection.conn

    # @staticmethod
    # def close_connected():
    #     if DBConnection is not None:
    #         DBConnection.conn.close()
    #         DBConnection.conn = None

