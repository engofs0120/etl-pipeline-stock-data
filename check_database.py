import sqlite3
import pandas as pd

# Veritabanına bağlan
conn = sqlite3.connect('database/stocks.db')

# Tabloları listele
cursor = conn.cursor()
cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
tables = cursor.fetchall()

print("VERİTABANINDAKİ TABLOLAR:")
print(tables)

if tables:
    print("\n" + "="*50)
    print("TABLO: stock_prices")
    print("="*50)
    
    # Satır sayısı
    result = pd.read_sql_query("SELECT COUNT(*) as total FROM stock_prices", conn)
    print(f"Toplam Satır: {result['total'][0]}")
    
    # İlk 5 satır
    df = pd.read_sql_query("SELECT * FROM stock_prices LIMIT 5", conn)
    print("\nİLK 5 SATIR:")
    print(df)
else:
    print("❌ Veritabanında tablo yok!")

conn.close()