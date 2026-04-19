import sqlite3

def check_db():
    conn = sqlite3.connect('backend/locfin.db')
    cursor = conn.cursor()
    
    types = ['college', 'mall', 'park', 'restaurant']
    for t in types:
        cursor.execute("SELECT COUNT(*) FROM services WHERE service_type=?", (t,))
        count = cursor.fetchone()[0]
        print(f"Type {t}: {count} entries")
        
        if count > 0:
            cursor.execute("SELECT name, city FROM services WHERE service_type=? LIMIT 3", (t,))
            rows = cursor.fetchall()
            for row in rows:
                print(f"  - {row[0]} ({row[1]})")
                
    conn.close()

if __name__ == "__main__":
    check_db()
