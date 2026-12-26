## Christmas Mystery: The Last Night — Oyun Durumu, Varlıklar ve Ses Yardımcıları

################################################################################
## Karakterler (SideImage bağlı — konuşan karakter sol sohbet çerçevesinde görünür)
################################################################################

define devin = Character("Dedektif Devin", color="#F0C97A", what_color="#F4EFE6", image="devin")
define edward = Character("Edward (Uşak)", color="#9BB1CC", what_color="#F4EFE6", image="edward")
define eleanor = Character("Eleanor Northcutt", color="#E07A8C", what_color="#F4EFE6", image="eleanor")
define victor = Character("Victor", color="#A3C49A", what_color="#F4EFE6", image="victor")
define samuel = Character("Dr. Samuel", color="#C5B0E0", what_color="#F4EFE6", image="samuel")
define margaret = Character("Margaret", color="#E5C185", what_color="#F4EFE6", image="margaret")
define narrator = Character(None, what_color="#E8DFD1", what_italic=True)

################################################################################
## Görsel Tanımları (16-bit Pixel Art — nearest=True)
################################################################################

## Arka Planlar (1280x720)
image bg_menu = Transform("images/bg/bg_menu.png", size=(1280, 720), nearest=True)
image bg_giris = Transform("images/bg/bg_giris.png", size=(1280, 720), nearest=True)
image bg_salon = Transform("images/bg/bg_salon.png", size=(1280, 720), nearest=True)
image bg_salon_bos = Transform("images/bg/bg_salon_bos.png", size=(1280, 720), nearest=True)
image bg_kutuphane = Transform("images/bg/bg_kutuphane.png", size=(1280, 720), nearest=True)
image bg_bahce = Transform("images/bg/bg_bahce.png", size=(1280, 720), nearest=True)
image bg_final_dogru = Transform("images/bg/bg_final_dogru.png", size=(1280, 720), nearest=True)
image bg_final_yanlis = Transform("images/bg/bg_final_yanlis.png", size=(1280, 720), nearest=True)

## Karakter Portreleri (ysize=520, orantılı fit)
image char_devin = Transform("images/chars/char_devin.png", xysize=(460, 520), fit="contain", nearest=True)
image char_edward = Transform("images/chars/char_edward.png", xysize=(460, 520), fit="contain", nearest=True)
image char_eleanor = Transform("images/chars/char_eleanor.png", xysize=(460, 520), fit="contain", nearest=True)
image char_victor = Transform("images/chars/char_victor.png", xysize=(460, 520), fit="contain", nearest=True)
image char_samuel = Transform("images/chars/char_samuel.png", xysize=(460, 520), fit="contain", nearest=True)
image char_margaret = Transform("images/chars/char_margaret.png", xysize=(460, 520), fit="contain", nearest=True)

## Sol Sohbet Kutusu Portreleri (SideImage — yüz ve omuz odaklı 148x160 net)
image side devin = Transform(Transform("images/chars/char_devin.png", crop=(0.02, 0.01, 0.96, 0.58), crop_relative=True), xysize=(148, 160), fit="cover", nearest=True)
image side edward = Transform(Transform("images/chars/char_edward.png", crop=(0.06, 0.02, 0.86, 0.54), crop_relative=True), xysize=(148, 160), fit="contain", nearest=True)
image side eleanor = Transform(Transform("images/chars/char_eleanor.png", crop=(0.06, 0.02, 0.86, 0.54), crop_relative=True), xysize=(148, 160), fit="contain", nearest=True)
image side victor = Transform(Transform("images/chars/char_victor.png", crop=(0.06, 0.02, 0.86, 0.54), crop_relative=True), xysize=(148, 160), fit="contain", nearest=True)
image side samuel = Transform(Transform("images/chars/char_samuel.png", crop=(0.06, 0.02, 0.86, 0.54), crop_relative=True), xysize=(148, 160), fit="contain", nearest=True)
image side margaret = Transform(Transform("images/chars/char_margaret.png", crop=(0.06, 0.02, 0.86, 0.54), crop_relative=True), xysize=(148, 160), fit="contain", nearest=True)

## İpucu İkonları (256x256 şeffaf PNG)
image clue_saat = Transform("images/clues/clue_saat.png", nearest=True)
image clue_iplik = Transform("images/clues/clue_iplik.png", nearest=True)
image clue_mektup = Transform("images/clues/clue_mektup.png", nearest=True)
image clue_gecit = Transform("images/clues/clue_gecit.png", nearest=True)
image clue_salter = Transform("images/clues/clue_salter.png", nearest=True)

## Arayüz Pixel-Art İkonları (game/images/ui/)
image ui_snowflake = Transform("images/ui/icon_snowflake.png", nearest=True)
image ui_moon = Transform("images/ui/icon_moon.png", nearest=True)
image ui_mansion_crest = Transform("images/ui/icon_mansion_crest.png", nearest=True)
image ui_magnifier = Transform("images/ui/icon_magnifier.png", nearest=True)
image ui_pin = Transform("images/ui/icon_pin.png", nearest=True)
image ui_sofa = Transform("images/ui/icon_sofa.png", nearest=True)
image ui_book = Transform("images/ui/icon_book.png", nearest=True)
image ui_tree = Transform("images/ui/icon_tree.png", nearest=True)

################################################################################
## Oyun Durumu Değişkenleri
################################################################################

default current_room = "salon"
default collected_clues = []
default questioned_suspects = []
default accused_suspect = None
default selected_clue_id = None
default edward_confronted = False
default eleanor_confronted = False
default victor_confronted = False
default thomas_ornament_seen = False
default final_phase = False

################################################################################
## Veri Sözlükleri, Dinamik Saat/Hedef, Ambiyans Kanalı ve Güvenli Ses Yardımcıları
################################################################################

init python:
    ## Sound Design Pack uyumlu ayrı ambiyans kanalı (bağımsız ses sürgüsü destekli)
    renpy.music.register_channel("ambience", mixer="ambience", loop=True)

    ROOM_ORDER = ["salon", "kutuphane", "bahce"]

    ROOMS = {
        "salon": {
            "id": "salon",
            "name": "Salon — Çalışma Alanı",
            "short_name": "Salon",
            "icon": "ui_sofa",
            "bg": "bg_salon",
            "ambience": "fireplace.ogg",
            "footstep": "footstep_wood.ogg",
            "hint": "Çalışma alanında kırık cep saati, kapı kolunda kırmızı iplik ve yılbaşı ağacında eski bir süs dikkat çekiyor.",
        },
        "kutuphane": {
            "id": "kutuphane",
            "name": "Kütüphane",
            "short_name": "Kütüphane",
            "icon": "ui_book",
            "bg": "bg_kutuphane",
            "ambience": "clock_ticking.ogg",
            "footstep": "footstep_carpet.ogg",
            "hint": "Çalışma odasından kalan yarım mektubu ve kitaplık arkasındaki gizli servis geçidini inceleyin.",
        },
        "bahce": {
            "id": "bahce",
            "name": "Bahçe — Sera ve Jeneratör",
            "short_name": "Bahçe",
            "icon": "ui_tree",
            "bg": "bg_bahce",
            "ambience": "blizzard_muffled.ogg",
            "footstep": "footstep_metal.ogg",
            "hint": "Kar fırtınasının altında jeneratör sigortası ve seradan uzanan çamurlu ayak izleri var.",
        },
    }

    CLUE_ORDER = ["saat", "iplik", "mektup", "gecit", "salter"]

    CLUES = {
        "saat": {
            "title": "Kırık Cep Saati",
            "room": "salon",
            "room_name": "Salon — Çalışma Alanı",
            "image": "clue_saat",
            "short_desc": "Tam 22.40'ta durmuş, camı çatlamış altın cep saati.",
            "detail_desc": (
                "Aaron Northcutt'ın cesedinin hemen yanında bulundu. Kadranı tam "
                "22.40'ta durmuş — elektriklerin kesildiği anla birebir aynı dakika. "
                "Aaron vurularak öldürülmüş; dışarıdaki şiddetli kar fırtınası silah "
                "sesini rüzgârın içinde boğmuş."
            ),
        },
        "iplik": {
            "title": "Kırmızı İplik",
            "room": "salon",
            "room_name": "Salon — Çalışma Alanı",
            "image": "clue_iplik",
            "short_desc": "Çalışma odası kapı koluna takılmış kırmızı atkı ipliği.",
            "detail_desc": (
                "Çalışma odasının kapı koluna takılı kalmış ince dokulu kırmızı bir "
                "yün iplik parçası. Eleanor Northcutt'ın atkısıyla aynı renk ve "
                "dokuda; Eleanor'un saat 22.12 civarında odaya girdiğini gösteriyor."
            ),
        },
        "mektup": {
            "title": "Yarım Kalmış Mektup",
            "room": "kutuphane",
            "room_name": "Kütüphane",
            "image": "clue_mektup",
            "short_desc": "Aaron'ın Edward'a hitaben yazdığı yarım kalmış mektup.",
            "detail_desc": (
                "Çalışma odasında bulunan, Edward'a hitaben yazılmış yarım mektup: "
                "\"Bu gece o kapının hesabını vereceksin. Her şeyi anlatacağım. Eğer "
                "susarsan, bütün emirleri kendi başına verdiğini söyleyeceğim.\" "
                "(Eleanor'un aldığı kişisel miras mektubuyla karıştırılmamalıdır.)"
            ),
        },
        "gecit": {
            "title": "Gizli Geçit ve Tabanca",
            "room": "kutuphane",
            "room_name": "Kütüphane",
            "image": "clue_gecit",
            "short_desc": "Kitaplık arkasındaki servis geçidi, eksik topuklu iz ve tabanca.",
            "detail_desc": (
                "Kitaplığın arkasındaki yeni yağlanmış servis geçidi doğrudan çalışma "
                "odasına açılıyor. Tozdaki taze ayak izlerinden birinin topuğunda eksik "
                "bir köşe var (Edward'ın yıpranmış topuğuyla örtüşür); ayrıca geçitte "
                "bırakılmış bir tabanca bulundu."
            ),
        },
        "salter": {
            "title": "Eksik Topuklu Ayak İzi ve Şalter",
            "room": "bahce",
            "room_name": "Bahçe — Sera ve Jeneratör",
            "image": "clue_salter",
            "short_desc": "Elle çıkarılıp takılmış sigorta, eksik topuklu iz ve sera çamuru.",
            "detail_desc": (
                "Jeneratör sigortası fırtınadan atmamış; kasıtlı olarak elle çıkarılıp "
                "yeniden takılmış. Zeminde topuğunda eksik köşe bulunan izler ve seradan "
                "gelen çamurlu ayak izleri, o geceki hareketleri ele veriyor."
            ),
        },
    }

    SUSPECT_ORDER = ["edward", "eleanor", "victor", "samuel", "margaret"]

    SUSPECTS = {
        "edward": {
            "name": "Edward",
            "age": 48,
            "role": "Malikâne Uşağı",
            "image": "char_edward",
            "summary": "12 yıldır bu evde hizmet ediyor; kemerinde büyük gümüş halkada anahtarlar taşır. 22.40 kesintisinde jeneratörde olduğunu söylüyor.",
            "label": "interrogate_edward",
        },
        "eleanor": {
            "name": "Eleanor Northcutt",
            "age": 26,
            "role": "Ailenin Mirasçısı",
            "image": "char_eleanor",
            "summary": "Aaron'ın yeğeni ve mirasçısı. 22.12 civarında çalışma odasına girip kendisine yazılan kişisel miras mektubunu aldı.",
            "label": "interrogate_eleanor",
        },
        "victor": {
            "name": "Victor",
            "age": 42,
            "role": "Daniel'in Küçük Kardeşi",
            "image": "char_victor",
            "summary": "1986 yangınının suçu ağabeyi Daniel'e yıkılmıştı. Gerçeği kanıtlayacak vardiya sayfasının peşinde malikâneye geldi.",
            "label": "interrogate_victor",
        },
        "samuel": {
            "name": "Dr. Samuel",
            "age": 51,
            "role": "Aile Doktoru",
            "image": "char_samuel",
            "summary": "Aaron'ı 22.20'de canlı gören son kişi. 1986'daki tartışmalı fabrika yangını raporunun altında imzası var.",
            "label": "interrogate_samuel",
        },
        "margaret": {
            "name": "Margaret",
            "age": 59,
            "role": "Malikâne Hizmetçisi",
            "image": "char_margaret",
            "summary": "1986 yangınında oğlu Thomas'ı kaybetti. 22.40 civarında kütüphane tarafından tanıdık gümüş anahtar sesi duydu.",
            "label": "interrogate_margaret",
        },
    }

    ROOM_HOTSPOTS = {
        "salon": [
            {"clue_id": "iplik", "x": 345, "y": 400},
            {"clue_id": "saat", "x": 495, "y": 540},
        ],
        "kutuphane": [
            {"clue_id": "mektup", "x": 565, "y": 490},
            {"clue_id": "gecit", "x": 870, "y": 360},
        ],
        "bahce": [
            {"clue_id": "salter", "x": 430, "y": 495},
        ],
    }

    ## Dinamik Saat ve Ana Hedef Yardımcıları (PDF Bölüm 3 — Zaman aşımı yok)
    def get_game_clock():
        if store.final_phase:
            return "00:00"
        mins = min(59, len(store.collected_clues) * 7 + len(store.questioned_suspects) * 5)
        return "23:{:02d}".format(mins)

    def get_time_left():
        if store.final_phase:
            return "00:00"
        mins = min(59, len(store.collected_clues) * 7 + len(store.questioned_suspects) * 5)
        rem = max(1, 60 - mins)
        return "{:02d}:00".format(rem)

    def get_main_objective():
        if len(store.collected_clues) < 5:
            return "Malikâneyi incele ve kanıtları topla ({}/5)".format(len(store.collected_clues))
        return "Kanıtlar tamam! Yemek salonunda katili açıkla."

    ## Güvenli Ses Çözümleyici (.ogg / .wav / .mp3 otomatik) ve Ses Fonksiyonları
    def resolve_audio_path(subdir, filename):
        if not filename:
            return None
        direct = "audio/" + subdir + "/" + filename
        if renpy.loadable(direct):
            return direct
        dot_idx = filename.rfind(".")
        stem = filename[:dot_idx] if dot_idx != -1 else filename
        for ext in (".ogg", ".wav", ".mp3"):
            candidate = "audio/" + subdir + "/" + stem + ext
            if renpy.loadable(candidate):
                return candidate
        return None

    def play_bgm_safe(filename, fadein=1.0, fadeout=1.0, volume=0.7):
        path = resolve_audio_path("bgm", filename)
        if path:
            if renpy.music.get_playing(channel="music") == path:
                renpy.music.set_volume(volume, delay=0.5, channel="music")
            else:
                renpy.music.set_volume(volume, delay=0.0, channel="music")
                renpy.music.play(
                    path,
                    channel="music",
                    loop=True,
                    fadein=fadein,
                    fadeout=fadeout,
                    if_changed=True,
                )

    def stop_bgm_safe(fadeout=0.6):
        renpy.music.stop(channel="music", fadeout=fadeout)

    def play_ambience_safe(filename, fadein=1.0, fadeout=1.0, volume=0.35):
        path = resolve_audio_path("ambience", filename)
        if path:
            if renpy.music.get_playing(channel="ambience") == path:
                renpy.music.set_volume(volume, delay=0.5, channel="ambience")
            else:
                renpy.music.set_volume(volume, delay=0.0, channel="ambience")
                renpy.music.play(
                    path,
                    channel="ambience",
                    loop=True,
                    fadein=fadein,
                    fadeout=fadeout,
                    if_changed=True,
                )

    def stop_ambience_safe(fadeout=0.6):
        renpy.music.stop(channel="ambience", fadeout=fadeout)

    def play_sfx_safe(filename, volume=0.9):
        path = resolve_audio_path("sfx", filename)
        if path:
            renpy.sound.set_volume(volume, delay=0.0, channel="sound")
            renpy.sound.play(path, channel="sound")

    ## Oyun İlerleme Yardımcıları
    def add_clue(clue_id):
        if clue_id in CLUES and clue_id not in store.collected_clues:
            store.collected_clues.append(clue_id)
            store.selected_clue_id = clue_id
            renpy.notify("✦ Yeni Kanıt Eklendi: " + CLUES[clue_id]["title"])
            return True
        if clue_id in CLUES:
            store.selected_clue_id = clue_id
        return False

    def mark_questioned(suspect_id):
        if suspect_id in SUSPECTS and suspect_id not in store.questioned_suspects:
            store.questioned_suspects.append(suspect_id)
            return True
        return False

    def stop_skipping():
        config.skipping = None

    def reset_game_state():
        stop_skipping()
        store.current_room = "salon"
        store.collected_clues = []
        store.questioned_suspects = []
        store.accused_suspect = None
        store.selected_clue_id = None
        store.edward_confronted = False
        store.eleanor_confronted = False
        store.victor_confronted = False
        store.thomas_ornament_seen = False
        store.final_phase = False
