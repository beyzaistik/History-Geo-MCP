from fastmcp import FastMCP
import sqlite3
import os

# Sunucuyu başlat
mcp = FastMCP("Tarih_Asistani")

# Veritabanı yolunu otomatik al (Dosya neredeyse orada arasın)
DB_PATH = os.path.join(os.path.dirname(__file__), 'tarih_rehberi.db')

@mcp.tool()
def yer_sorgula(ilce_adi: str) -> str:
    """Belirli bir ilçedeki tarihi mekanları veritabanından sorgular."""
    try:
        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()
        
        # SQL sorgusu
        cursor.execute("SELECT ad, donem, aciklama FROM yerler WHERE ilce LIKE ?", (f"%{ilce_adi}%",))
        sonuclar = cursor.fetchall()
        conn.close()
        
        if not sonuclar:
            return f"'{ilce_adi}' ilçesi için sistemde kayıtlı bir yer bulunamadı."
        
        yanit = f"{ilce_adi} ilçesindeki tarihi yerler:\n"
        for ad, donem, aciklama in sonuclar:
            yanit += f"📍 {ad}\n   - Dönem: {donem}\n   - Açıklama: {aciklama}\n\n"
        return yanit
    except Exception as e:
        return f"Bir hata oluştu: {str(e)}"

if __name__ == "__main__":
    mcp.run()