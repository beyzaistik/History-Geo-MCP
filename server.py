from fastmcp import FastMCP
import sqlite3

# FastMCP sunucusunu başlat
mcp = FastMCP("Tarih_Asistani")

@mcp.tool()
def yer_sorgula(ilce_adi: str) -> str:
    """Belirli bir ilçedeki tarihi mekanları veritabanından getirir."""
    conn = sqlite3.connect('C:/Users/LenovO/Desktop/tarih_asistani/tarih_rehberi.db')
    cursor = conn.cursor()
    
    # SQL sorgusu ile ilçeye göre filtrele
    cursor.execute("SELECT ad, donem, aciklama FROM yerler WHERE ilce LIKE ?", (f"%{ilce_adi}%",))
    sonuclar = cursor.fetchall()
    conn.close()
    
    if not sonuclar:
        return f"{ilce_adi} ilçesi için sistemde kayıtlı bir tarihi yer bulunamadı."
    
    yanit = f"{ilce_adi} ilçesindeki tarihi yerler:\n"
    for ad, donem, aciklama in sonuclar:
        yanit += f"- {ad} (Dönem: {donem}): {aciklama}\n"
    return yanit

if __name__ == "__main__":
    mcp.run()