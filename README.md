# History-Geo MCP: Kişisel Tarih ve Coğrafya Veri Sunucusu

Bu proje, **Model Context Protocol (MCP)** standartlarını kullanarak yerel bir **SQLite** veritabanı ile yapay zeka (LLM) modelleri arasında köprü kuran profesyonel bir veri sunucusudur. 

##  Proje Vizyonu
Yapay zeka modellerinin statik bilgilerini aşmak ve onlara yerel, özel verilerle (İzmir ve çevresi tarihi mekanlar gibi) bağlam kazandırmak amacıyla geliştirilmiştir. Bu sistem sayesinde Claude Desktop gibi arayüzler, bilgisayarınızdaki veritabanını bir "araç" (tool) gibi kullanabilir.

##  Sistem Mimarisi ve Teknik Detaylar
Proje, taşınabilirlik ve sürdürülebilirlik ilkeleri gözetilerek inşa edilmiştir:

*   **Dinamik Dosya Yönetimi:** Kod içerisinde sabit dosya yolları (C:/Users/...) yerine `os.path` modülü kullanılmıştır. Bu sayede proje, herhangi bir bilgisayarda klasör yapısından bağımsız olarak çalışabilir.
*   **Veri Katmanı:** SQLite veritabanı motoru tercih edilmiştir. Veritabanı tek bir `.db` dosyası halindedir ve ek bir kurulum gerektirmeden her ortamda sorgulanabilir.
*   **Protokol Katmanı:** Python ve **FastMCP** kütüphanesi ile yapılandırılmıştır.

##  Kurulum ve Çalıştırma Talimatları
Bu projeyi başka bir bilgisayarda çalıştırmak için aşağıdaki adımları izleyin:

### 1. Gereksinimlerin Yüklenmesi
Öncelikle gerekli kütüphaneyi terminal üzerinden yükleyin:
```bash
pip install fastmcp
```

### 2. Veritabanının Hazırlanması
Veritabanı tablosunu oluşturmak ve örnek verileri (Yeşilova Höyüğü, Kadifekale vb.) içeri aktarmak için kurulum dosyasını çalıştırın:

```bash
python data_setup.py
```

### 3. Sunucuyu Başlatma
Sunucuyu yerel makinenizde aktif hale getirmek için terminale şu komutu yazın:

```bash
python server.py
```

##  Kullanılan Yetenekler (Tools)
Sistem, yapay zekanın veritabanı ile konuşmasını sağlayan şu fonksiyonel aracı barındırır:

*   **`yer_sorgula(ilce_adi)`**: Kullanıcının doğal dilde verdiği ilçe ismini (örneğin: "Bornova") algılar. Arka planda veritabanında `LIKE` operatörü ile akıllı filtreleme yaparak; mekanın adını, tarihsel dönemini ve kısa açıklamasını doğrudan yapay zekaya aktarır. Bu sayede LLM, sadece veritabanında var olan güncel ve yerel bilgileri kullanarak yanıt üretir.
