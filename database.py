import mysql.connector

def connect_database():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="12345",   # change this
        database="customer_platform"
    )

    return connection


# Test Connection
if __name__ == "__main__":

    try:
        conn = connect_database()

        print("=" * 50)
        print("MySQL Connected Successfully")
        print("=" * 50)

        conn.close()

    except Exception as e:

        print("Connection Error")
        print(e)