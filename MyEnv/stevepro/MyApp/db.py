import psycopg2
 
conn = psycopg2.connect(host ='localhost',dbname ='postgres', user = 'postgres', password = '@QR1471#r.sik', port ='5432')
print("Database connection successful!")
cursor = conn.cursor()
cursor.execute(
    """
    CREATE TABLE IF NOT EXISTS users (
        id SERIAL PRIMARY KEY,
        name VARCHAR(200) NOT NULL,
        email VARCHAR(200) NOT NULL
    );
    """
)
cursor.execute("""
               INSERT INTO users(name,email) VALUES(%s,%s)
""", ("stephen","stephenithathu@gmail.com"))

cursor.execute("SELECT * FROM users WHERE email = %s", ("stephenithathu@gmail.com",))
# user = cursor.fetchall()
# print(user)


conn.commit()
cursor.close()
conn.close()