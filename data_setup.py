import sqlite3
import os

def veritabani_kur():
    # Mevcut db dosyasını bul ve temizle (taze bir başlangıç için)
    db_yolu = 'tarih_rehberi.db'
    
    conn = sqlite3.connect(db_yolu)
    cursor = conn.cursor()

    # Eski tablo varsa silelim ki veriler çakışmasın
    cursor.execute('DROP TABLE IF EXISTS yerler')

    # Tabloyu oluştur
    cursor.execute('''
    CREATE TABLE yerler (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        ad TEXT NOT NULL,
        ilce TEXT NOT NULL,
        donem TEXT,
        aciklama TEXT
    )
    ''')

    # Örnek veriler
    veriler = [
        ('Yeşilova Höyüğü', 'Bornova', 'Neolitik Çağ', 'İzmirin bilinen en eski yerleşimi.'),
        ('Belkahve Geçidi', 'Bornova', 'Kurtuluş Savaşı', 'Atatürkün İzmiri ilk gördüğü nokta.'),
        ('Homer Vadisi', 'Bornova', 'Antik Dönem', 'Efsanevi ozan Homerosun yaşadığına inanılan yer.'),
        ('Kadifekale', 'Konak', 'Helenistik Dönem', 'Büyük İskender tarafından yaptırılan kale.'),
        ('Efes Antik Kenti', 'Selçuk', 'Roma Dönemi', 'Dünyanın en önemli antik şehirlerinden biri.')
    ]

    cursor.executemany('INSERT INTO yerler (ad, ilce, donem, aciklama) VALUES (?,?,?,?)', veriler)
    conn.commit()
    conn.close()
    print(f"Başarılı: {db_yolu} oluşturuldu ve veriler eklendi!")

if __name__ == "__main__":
    veritabani_kur()