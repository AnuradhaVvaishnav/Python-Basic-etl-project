from airtableSchema import create_connection

conn = create_connection()

if conn:
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM airtable_records")
    records = cursor.fetchall()
    for record in records:
        print(record)
    conn.close()
else:
    print("Failed to connect to database")