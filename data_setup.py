import sqlite3

def veritabani_kur():
    # Veritabanı dosyasını oluştur
    conn = sqlite3.connect('tarih_rehberi.db')
    cursor = conn.cursor()

    # Tabloyu oluştur (id, ad, ilce, donem, aciklama)
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS yerler (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        ad TEXT,
        ilce TEXT,
        donem TEXT,
        aciklama TEXT
    )
    ''')

    # Bornova ve çevresi için örnek veriler
    veriler = [
        ('Yeşilova Höyüğü', 'Bornova', 'Neolitik Çağ', 'İzmirin bilinen en eski yerleşimi.'),
        ('Belkahve Geçidi', 'Bornova', 'Kurtuluş Savaşı', 'Atatürkün İzmiri ilk gördüğü nokta.'),
        ('Homer Vadisi', 'Bornova', 'Antik Dönem', 'Efsanevi ozan Homerosun yaşadığına inanılan yer.'),
        ('Kadifekale', 'Konak', 'Helenistik Dönem', 'Büyük İskender tarafından yaptırılan kale.')
    ]

    cursor.executemany('INSERT INTO yerler (ad, ilce, donem, aciklama) VALUES (?,?,?,?)', veriler)
    conn.commit()
    conn.close()
    print("Veritabanı ve örnek veriler hazır!")

if __name__ == "__main__":
    veritabani_kur()