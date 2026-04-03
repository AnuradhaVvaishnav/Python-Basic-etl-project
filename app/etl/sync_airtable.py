import json
from datetime import datetime
from app.db.mysql import get_connection
from app.services.airtable_service import fetch_all_records

def sync():
    conn = get_connection()
    cursor = conn.cursor()
    now = datetime.now()

    records = fetch_all_records()
    
    for record in records:
        cursor.execute("""
            INSERT INTO airtable_records (id, created_time, fields_json, last_updated)
            VALUES (%s, %s, %s, %s)
            ON DUPLICATE KEY UPDATE
                fields_json = VALUES(fields_json),
                last_updated = VALUES(last_updated)
        """, (
            record["id"],
            record["createdTime"],
            json.dumps(record["fields"]),
            now
        ))

    conn.commit()
    cursor.close()
    conn.close()
