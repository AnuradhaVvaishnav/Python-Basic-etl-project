import os
import mysql.connector
from mysql.connector import Error
import requests     
from dotenv import load_dotenv
from datetime import datetime
import json

# Load environment variables    
load_dotenv()

# Airtable configuration
BASE_URL = os.getenv("AIRTABLE_BASE_URL")
API_VERSION = os.getenv("AIRTABLE_API_VERSION")
BASE_ID = os.getenv("AIRTABLE_DEFAULT_BASE_ID")
TABLE_ID = os.getenv("AIRTABLE_OSR_CONTRACTS_TABLE")
URL = f"{BASE_URL}/{API_VERSION}/{BASE_ID}/{TABLE_ID}"

HEADERS = {
    "Authorization": f"Bearer {os.getenv('AIRTABLE_PERSONAL_ACCESS_TOKEN')}",
    "Content-Type": "application/json"
}

def fetch_airtable_data():
    records = []
    offset = None

    while True:
        params = {}
        if offset:
            params["offset"] = offset

        response = requests.get(URL, headers=HEADERS, params=params)
        response.raise_for_status()

        data = response.json()
        records.extend(data["records"])

        offset = data.get("offset")
        if not offset:
            break

    return records


# Database setup
def create_connection():
    try:
        conn = mysql.connector.connect(
            host=os.getenv("MYSQL_HOST"),
            user=os.getenv("MYSQL_USER"),
            password=os.getenv("MYSQL_PASSWORD"),
            database=os.getenv("MYSQL_DATABASE"),
            port=os.getenv("MYSQL_PORT", 3306)
        )
        print("Connected to MySQL database" ,conn)
        return conn
    except Error as e:
        print(f"Error connecting to MySQL: {e}")
        raise

def setup_database():
    # First connect without database to create it if not exists
    try:
        conn = mysql.connector.connect(
            host=os.getenv("MYSQL_HOST"),
            user=os.getenv("MYSQL_USER"),
            password=os.getenv("MYSQL_PASSWORD"),
            port=os.getenv("MYSQL_PORT", 3306)
        )
        print("Connected to MySQL database" ,conn)
        cursor = conn.cursor()
        cursor.execute(f"CREATE DATABASE IF NOT EXISTS {os.getenv('MYSQL_DATABASE')}")
        cursor.close()
        conn.close()
        
        # Now connect to the database
        conn = create_connection()
        cursor = conn.cursor()
        
        # Create table if it doesn't exist
        cursor.execute('''
        CREATE TABLE IF NOT EXISTS airtable_records (
            id VARCHAR(255) PRIMARY KEY,
            created_time DATETIME,
            fields_json JSON,
            last_updated DATETIME,
            INDEX idx_created_time (created_time)
        ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci
        ''')
        
        conn.commit()
        return conn
        
    except Error as e:
        print(f"Error setting up database: {e}")
        raise

# Database operations
def save_records(conn, records):
    cursor = conn.cursor()
    current_time = datetime.now()
    
    for record in records:
        try:
            cursor.execute('''
                INSERT INTO airtable_records 
                (id, created_time, fields_json, last_updated)
                VALUES (%s, %s, %s, %s)
                ON DUPLICATE KEY UPDATE 
                    fields_json = VALUES(fields_json),
                    last_updated = VALUES(last_updated)
            ''', (
                record.get('id'),
                record.get('createdTime'),
                json.dumps(record.get('fields', {})),
                current_time
            ))
        except Error as e:
            print(f"Error saving record {record.get('id')}: {e}")
            conn.rollback()
        else:
            conn.commit()


def main():
    # Initialize database
    try:
        conn = setup_database()
        
        # Fetch data from Airtable
        print("Fetching data from Airtable...")
        records = fetch_airtable_data()
        print(f"Fetched {len(records)} records")
        
        # Save to database
        print("Saving to MySQL database...")
        save_records(conn, records)
        print("Data saved successfully!")
        
        # Example: Query and print first 5 records
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT id, created_time FROM airtable_records ORDER BY created_time DESC LIMIT 5")
        print("\nLatest 5 records in database:")
        for row in cursor.fetchall():
            print(f"ID: {row['id']}, Created: {row['created_time']}")
            
    except Error as e:
        print(f"Database error: {e}")
    except Exception as e:
        print(f"An error occurred: {e}")
    finally:
        if conn and conn.is_connected():
            cursor.close()
            conn.close()
            print("MySQL connection closed")

if __name__ == "__main__":
    main()