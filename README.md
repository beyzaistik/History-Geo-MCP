#  History-Geo MCP: Kişisel Tarih ve Coğrafya Veri Sunucusu

Bu çalışma, **Model Context Protocol (MCP)** standartları kullanılarak geliştirilmiş, yerel bir veritabanı ile yapay zeka (LLM) arasında köprü kuran özel bir sistemdir. Proje, bilgisayarımda bulunan yerel verileri Claude Desktop arayüzü üzerinden sorgulanabilir hale getirmektedir.

##  Proje Vizyonu
Yapay zeka modelleri genellikle statik ve genel bilgilere sahiptir. Bu proje ile hedeflediğim nokta, yapay zekayı kendi bilgisayarımdaki **SQLite** veritabanıyla entegre ederek; sadece bana özel veya yerel kaynaklardaki verilere (İzmir ve çevresi tarihi mekanlar gibi) hakim bir asistan oluşturmaktır.

##  Sistem Mimarisi
Sistem üç ana bileşenden oluşmaktadır:

1. **Veri Katmanı (SQLite):** İzmir'in Bornova ve çevresindeki tarihi noktaların (Yeşilova Höyüğü, Belkahve vb.) dönem ve açıklama bazlı saklandığı `tarih_rehberi.db` dosyası.
2. **Protokol Katmanı (FastMCP):** Python diliyle yazılmış, veritabanı sorgularını yapay zekanın anlayabileceği "araçlara" (tools) dönüştüren MCP sunucusu.
3. **Arayüz Katmanı (Claude Desktop):** Sunucuya bağlanan ve `yer_sorgula` yeteneğini kullanarak kullanıcıyla doğal dilde etkileşime geçen istemci.

---

##  Kullanılan Teknolojik Araçlar
* **Python:** Arka plan mantığı ve veritabanı yönetimi.
* **FastMCP Library:** Modern Model Context Protocol standartlarının uygulanması.
* **SQL Server Mantığı & SQLite:** İlişkisel veritabanı yönetimi ve sorgulama süreçleri.
* **VS Code:** Kod geliştirme ve terminal operasyonları.

---

## Uygulanan Fonksiyonlar ve Yetenekler

### Veritabanı Otomasyonu (`data_setup.py`)
Sistem ilk aşamada veritabanı tablolarını otomatik olarak oluşturur ve normalize edilmiş verileri tabloya işler. Bu sayede veri bütünlüğü sağlanır.

### Akıllı Sorgu Aracı (`yer_sorgula`)
Yapay zeka, kullanıcıdan gelen "Bornova'da ne var?" gibi bir isteği algıladığında arka planda `server.py` üzerinden SQL sorgusu çalıştırır. 
* **Sorgu Mantığı:** `SELECT ad, donem, aciklama FROM yerler WHERE ilce LIKE ?`
* **Sonuç:** Kullanıcıya sadece ilgili ilçedeki tarihsel dönemler ve açıklamalar filtrelenerek sunulur.