# Christmas Mystery: The Last Midnight — Görsel & Ses Varlık Rehberi

Bu belge, **Christmas Mystery: The Last Midnight** (Ren'Py 8.x, `1280x720`, 16-bit pixel art) projesi için tüm görsel ve ses dosyalarının birebir dosya adlarını, boyutlarını, klasör yerleşimini, lisans takip notlarını ve oyunun internetsiz paketlenme adımlarını içerir.

> **Önemli:** Oyun tüm görselleri `nearest=True` piksel ölçekleme ile, tüm sesleri ise güvenli `renpy.loadable()` kontrolü ile yükler. İlgili klasöre **birebir aynı dosya adıyla** yeni bir görsel veya `.ogg` ses dosyası bıraktığınızda, hiçbir `.rpy` kodunu düzenlemeden oyun otomatik olarak yeni varlığı kullanır.

---

## 1. Görsel Varlıklar (Ahsen İçin Rehber)

Renk paleti referansı: Koyu lacivert (`#0D1321`), bordo (`#6B1D2F`), sıcak altın/mum ışığı (`#F5D08A`), kar beyazı (`#E8EEF5`), ahşap kahve (`#3B2621`).

### 1.1. Karakter Portreleri — `game/images/chars/` (**6/6 TAMAMLANDI — %100 GERÇEK PIXEL-ART**)

Tüm 6 karakterin yüksek kaliteli gerçek pixel-art görselleri oyuna eklenmiştir (5 şeffaf `720x960` RGBA şüpheli çizimi + Dedektif Devin Vance gerçek karakter sayfasından ince gotik çerçevesiyle kırpılmış `551x1001` portre; `SideImage` ile konuşan karakterin portresi diyalog kutusunun solunda görünür):

| Dosya Adı | Durum | Mevcut Boyut | Açıklama |
| :--- | :--- | :--- | :--- |
| `char_devin.png` | **Eklendi (Gerçek Çizim)** | `551x1001` PNG | Dedektif Devin Vance (34, Dedektif) — fötr şapka, gözlük, kürk yakalı palto; gerçek karakter sayfasından ince gotik çerçevesiyle kırpıldı. |
| `char_edward.png` | **Eklendi (Gerçek Şeffaf PNG)** | `720x960` RGBA | Edward (48, Malikâne Uşağı) — belden üstü şeffaf karakter çizimi (kemerinde büyük gümüş halkalı anahtarlarla). |
| `char_eleanor.png` | **Eklendi (Gerçek Şeffaf PNG)** | `720x960` RGBA | Eleanor (26, Ailenin Mirasçısı — kırmızı atkılı) — belden üstü şeffaf karakter çizimi. |
| `char_victor.png` | **Eklendi (Gerçek Şeffaf PNG)** | `720x960` RGBA | Victor (42, Daniel'in Küçük Kardeşi) — belden üstü şeffaf karakter çizimi. |
| `char_samuel.png` | **Eklendi (Gerçek Şeffaf PNG)** | `720x960` RGBA | Dr. Samuel (51, Aile Doktoru) — belden üstü şeffaf karakter çizimi. |
| `char_margaret.png` | **Eklendi (Gerçek Şeffaf PNG)** | `720x960` RGBA | Margaret (59, Malikâne Hizmetçisi) — belden üstü şeffaf karakter çizimi. |

> **Not:** Diyalog kutusunda konuşan karakterin portresi `SideImage` olarak sol çerçevede otomatik gösterilir (5 şeffaf şüpheli PNG'si ve Devin portresi yüz/omuz odaklı kırpılarak koyu lacivert çerçeve içinde net görünür).

### 1.2. Arka Planlar — `game/images/bg/` (**9/9 TAMAMLANDI — 4 Oda + Menü/Giriş/Final**)

Tüm 9 arka plan **`1280x720` PNG** formatında yerleştirilmiştir:

| Dosya Adı | Durum | Boyut | Sahne & Hotspot Hizalama Notu |
| :--- | :--- | :--- | :--- |
| `bg_menu.png` | **Eklendi (Gerçek Çizim)** | `1280x720` | Altın *"Christmas Mystery: The Last Midnight"* logolu ve sol alt ahşap menü çerçeveli ana menü arka planı. |
| `bg_giris.png` | **Eklendi (Gerçek Çizim)** | `1280x720` | Karlı gotik malikâne dış cephesi ve Dedektif Devin — açılış dış kapı sahnesi için. |
| `bg_salon.png` | **Eklendi (Gerçek Çizim)** | `1280x720` | Salon — solda süslenmiş büyük yılbaşı ağacı (`Thomas'ın Süsü (1986)` ~ `x:310, y:370`), sağda yanan şömine ve final yüzleşme sahnesi. |
| `bg_calisma.png` | **Eklendi (Gerçek Çizim)** | `1280x720` | Aaron'ın cesedinin masanın başında olduğu Çalışma Odası. Hotspot hizalaması: kapı kolu (`iplik` ~ `x:330, y:395`), halıdaki kırık saat (`saat` ~ `x:455, y:545`), masadaki yarım mektup (`mektup` ~ `x:650, y:455`). |
| `bg_salon_bos.png` | **Eklendi (Gerçek Çizim)** | `1280x720` | Cesetsiz temiz çalışma odası görseli. |
| `bg_kutuphane.png` | **Eklendi (Gerçek Çizim)** | `1280x720` | Yüksek kitaplıklı ve merdivenli kütüphane. Hotspot hizalaması: sağ merdivenli kitaplık gizli geçidi (`gecit` ~ `x:870, y:370`). |
| `bg_bahce.png` | **Eklendi (Gerçek Çizim)** | `1280x720` | Karlı malikâne bahçesi, çeşme, yılbaşı ağacı ve karda ayak izleri. Hotspot hizalaması: sol-alt ayak izleri/şalter (`salter` ~ `x:430, y:495`). |
| `bg_final_dogru.png` | **Eklendi (Yeni Gerçek Çizim)** | `1280x720` | Thomas'ın fotoğraflı süsü + yeni yıl sofrası: *"VAKA ÇÖZÜLDÜ — GERÇEK ASLA ÖLMEZ."* (Doğru Final + Son Söz). |
| `bg_final_yanlis.png` | **Eklendi (Yeni Gerçek Çizim)** | `1280x720` | Şöminede yanan belgeler ve fotoğraf: *"VAKA ÇÖZÜLEMEDİ — BAZI YALANLAR SONSUZA DEK YAŞAR."* (4 Yanlış Final). |

### 1.3. İpucu İkonları — `game/images/clues/` (**5/5 TAMAMLANDI — GERÇEK ÇİZİM, ŞEFFAF RGBA**)

Tüm 5 ipucu ikonu gerçek yüksek kaliteli çizimlerden dış kenar BFS flood-fill ile şeffaf arka planlı **`256x256` RGBA PNG** olarak işlenip eklenmiştir:

| Dosya Adı | Durum | Boyut | İpucu Açıklaması |
| :--- | :--- | :--- | :--- |
| `clue_saat.png` | **Eklendi (Gerçek Çizim)** | `256x256` RGBA | Kırık Cep Saati — camı çatlak, **22:40**'ta durmuş altın cep saati. |
| `clue_iplik.png` | **Eklendi (Gerçek Çizim)** | `256x256` RGBA | Kırmızı İplik — çalışma odası kapı koluna takılmış koyu kırmızı yün atkı lifi. |
| `clue_mektup.png` | **Eklendi (Gerçek Çizim)** | `256x256` RGBA | Yarım Kalmış Mektup — Aaron'ın Edward'a hitaben yazdığı parşömen mektup. |
| `clue_gecit.png` | **Eklendi (Gerçek Çizim)** | `256x256` RGBA | Gizli Geçit ve Tabanca — gizli geçitte bırakılmış eski altıpatlar tabanca. |
| `clue_salter.png` | **Eklendi (Gerçek Çizim)** | `256x256` RGBA | Eksik Topuklu Ayak İzi ve Şalter — topuğunda eksik köşe bulunan çamurlu ayak izi. |

> **Durum Özeti:** Projedeki **20/20 ana görsel** (9 arka plan, 6 karakter portresi, 5 şeffaf ipucu) ve `game/images/ui/` altındaki **9 adet şeffaf RGBA pixel-art UI ikonu** (`icon_snowflake.png`, `icon_moon.png`, `icon_mansion_crest.png`, `icon_magnifier.png`, `icon_pin.png`, `icon_sofa.png`, `icon_desk.png`, `icon_book.png`, `icon_tree.png`) eksiksiz tamamlanmıştır.

---

## 2. Ses Tasarım Paketi (23/23 Ses Dosyası Eklendi — Sound Design Pack)

Sound Design Pack'teki **23 ses dosyasının tamamı** (`5 BGM` + `4 Ambiyans` + `14 SFX`) `tools/generate_audio.py` ile 22050 Hz 16-bit PCM **`.wav`** formatında (pürüzsüz crossfade loop'lu gotik 16-bit müzik, ortam ve efektler) üretilip oyuna gömülmüştür!

> **Özel Ses Değiştirme Notu (Mahammad İçin):** Oyun `.ogg` / `.wav` / `.mp3` otomatik ses çözümleyici kullanır. İleride özel kayıt veya Snowchip/Pixabay `.ogg` dosyalarını aynı klasöre birebir aynı temel adla (ör. `m1_winter_wind.ogg`) koyduğunuzda, oyun otomatik olarak yeni dosyayı kullanır (ister `.wav` dosyasının üzerine yazın, ister `.ogg` olarak ekleyin).

### 2.1. Müzikler (BGM) — `game/audio/bgm/` (**5/5 Eklendi**)

| Dosya Adı | Durum | Kullanım Yeri / Atmosfer |
| :--- | :--- | :--- |
| `m1_winter_wind.wav` | **Eklendi** | Ana menü ve açılış soğuk kış atmosferi (C minör ambient pad + rüzgâr + kristal piyano) |
| `m2_gothic_piano.wav` | **Eklendi** | Malikâne içi keşif (D minör sakin gotik piyano arpejleri) |
| `m3_noir_crime.wav` | **Eklendi** | Şüpheli sorgulamaları ve ipucu gerilimi (noir yürüyen bas + minör 7'li piyano) |
| `m4_haunted_past.wav` | **Eklendi** | Derin sırlar, 1986 yangını, yüzleşme ve yanlış finaller (karanlık melankolik ağıt) |
| `m5_hope_despair.wav` | **Eklendi** | Doğru final sahnesi ve Son Söz kapanışı (duygusal şafak piyanosu) |

### 2.2. Ambiyans Döngüleri — `game/audio/ambience/` (**4/4 Eklendi**)

| Dosya Adı | Durum | Kullanım Yeri |
| :--- | :--- | :--- |
| `blizzard_muffled.wav` | **Eklendi** | Bahçe sahnesi ve içeriden duyulan boğuk kış fırtınası |
| `fireplace.wav` | **Eklendi** | Salon — sıcak şömine alev uğultusu ve odun çıtırtıları |
| `clock_ticking.wav` | **Eklendi** | Kütüphane — eski sarkaçlı duvar saati tok tik-tak döngüsü |
| `generator_hum.wav` | **Eklendi** | Bahçe / jeneratör ve elektrik kesintisi uğultusu |

### 2.3. Ses Efektleri (SFX) — `game/audio/sfx/` (**14/14 Eklendi**)

| Dosya Adı | Durum | Tetiklendiği An |
| :--- | :--- | :--- |
| `footstep_wood.wav` | **Eklendi** | Salon zemininde oda geçişi / yürüyüş |
| `footstep_carpet.wav` | **Eklendi** | Kütüphane halısında oda geçişi / yürüyüş |
| `footstep_metal.wav` | **Eklendi** | Bahçe / taş-metal zeminde geçiş |
| `door_creak.wav` | **Eklendi** | Kapı veya gizli geçit açılışı |
| `door_heavy.wav` | **Eklendi** | Ağır malikâne kapısı kapanışı |
| `clue_important.wav` | **Eklendi** | Yeni ipucu keşfedildiğinde |
| `paper_rustle.wav` | **Eklendi** | Mektup veya not incelendiğinde |
| `keys_jingle.wav` | **Eklendi** | Anahtar / uşak detaylarında |
| `light_switch.wav` | **Eklendi** | Şalter veya elektrik kesintisi anında |
| `heartbeat_suspense.wav` | **Eklendi** | Suçlama ekranı veya itiraf öncesi sessizlik gerilimi |
| `suspense_sting.wav` | **Eklendi** | Çarpıcı çelişki / itiraf darbesi |
| `clock_twelve.wav` | **Eklendi** | Gece yarısı / 22:40 saat vurgusu ve final çanı |
| `fire_crackling.wav` | **Eklendi** | Şömine ve belge yakma sahneleri |
| `ui_click.wav` | **Eklendi** | Arayüz buton tıklamaları |

### 2.4. Lisans ve Atıf Takibi (Snowchip CC0 & Pixabay)

- **Snowchip (CC0 / Public Domain):** CC0 lisanslı müzik ve ses efektleri hem ticari hem ticari olmayan projelerde atıf zorunluluğu olmadan özgürce kullanılabilir. Yine de ekip emeği gereği `Hakkında (About)` ekranında teşekkür eklenmesi iyi bir pratiktir.
- **Pixabay (Pixabay Content License):** Pixabay'den indirilen sesler oyun içine gömülü şekilde ücretsiz kullanılabilir; ancak ses dosyaları tek başına stok/ses paketi olarak yeniden dağıtılamaz. Telif uyuşmazlığı yaşamamak için projede kullanılan her Pixabay sesinin **dosya adı, indirme bağlantısı ve sanatçı adını** ayrı bir ekip notunda (veya Sound Design Pack PDF'i yanında) arşivlemeniz önerilir.

---

## 3. Ren'Py Launcher ile Çalıştırma ve İnternetsiz Paketleme

### 3.1. Oyunu Çalıştırma ve Kontrol Etme
1. **Ren'Py Launcher** (`renpy.exe`) uygulamasını açın.
2. Sağ alttaki **Preferences → Projects Directory** kısmından `ChristmasMystery` klasörünün üst dizinini seçin (ör. `C:\Users\osman\.gemini\antigravity\scratch`).
3. Sol listeden **ChristmasMystery** projesini seçin.
4. Önce **Check Script (Lint)** butonuna basıp `0` hata aldığınızı doğrulayın.
5. **Launch Project** butonuna basarak oyunu doğrudan test edin.

### 3.2. İnternetsiz Çalışabilir Paket (Build Distributions)
1. Ren'Py Launcher'da **ChristmasMystery** seçiliyken sağ menüden **Build Distributions** seçeneğine tıklayın.
2. Dağıtım hedeflerinden ihtiyacınıza göre **PC: Windows and Linux** (veya **Windows** / **Mac**) kutusunu işaretleyin.
3. `game/options.rpy` içindeki `build.classify` kuralları gereği yalnızca `game/` altındaki oyun dosyaları paketlenir; geliştirme araçları (`tools/`, `ASSETS_README.md`) dağıtım arşivini gereksiz yere büyütmez.
4. **Build** butonuna tıklayın. Ren'Py, proje klasörünün hemen yanında `ChristmasMystery-1.0-dists` klasörü içine tamamen **internetsiz çalışabilen** (tüm görselleri, sesleri, fontları ve Ren'Py çalışma zamanını barındıran) `.zip` paketini üretecektir.
5. Paketi teslim etmeden önce `.zip` dosyasını başka bir klasöre çıkarıp içindeki `ChristmasMystery.exe` dosyasını internet bağlantısı kapalıyken çalıştırarak son testi yapın.

---

## 4. Yardımcı Geliştirme Scriptleri

- `tools/generate_ui_icons.py`: Saf Python ile `game/images/ui/` altındaki 9 şeffaf pixel-art UI ikonunu üretir.
- `tools/generate_audio.py`: Saf Python (`wave`, `math`, `random`, `array`) ile Sound Design Pack'teki 23 `.wav` ses dosyasının tamamını (`5 bgm` + `4 ambience` + `14 sfx`) üretir.
- `tools/import_real_assets.ps1`: Tüm gerçek arka planları (`1280x720` PNG), 5 şeffaf şüpheli sprite'ını (`720x960` RGBA PNG) ve 5 şeffaf ipucu görselini (`256x256` RGBA PNG) oyuna aktarır.
- `tools/extract_real_portraits.ps1`: Dedektif Devin Vance'in gerçek karakter sayfasından (`devin_sheet.jpg`) sol büyük portreyi ince gotik çerçevesiyle kırparak `game/images/chars/char_devin.png` olarak kaydeder (5 şeffaf şüpheli PNG'sine dokunmaz).
- `tools/generate_assets.py`: İlk geliştirme aşaması için arşiv niteliğinde saf Python pixel-art üreteci; varsayılan çalışmada **19/19 gerçek görselin hiçbirine dokunmaz** (yalnızca `--overwrite-all` ile çalışır).
