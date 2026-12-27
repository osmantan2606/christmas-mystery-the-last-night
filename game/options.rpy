## Christmas Mystery: The Last Midnight — Proje Ayarları (Ren'Py 8.x)

define config.name = _("Christmas Mystery: The Last Midnight")
define gui.show_name = True
define config.version = "1.1.0"

define gui.about = _p("""
31 Aralık 1998, saat 23:00. Kar fırtınasının kopardığı Northcutt Malikânesi'nde
Aaron Northcutt çalışma odasında ölü bulunur. Beş şüpheli, on iki yıllık bir
yangın sırrı ve gece yarısından önce çözülmesi gereken tek bir cinayet.

Dedektif Devin olarak odaları araştırın, ipuçlarını toplayın, şüphelileri
sorgulayın ve gerçek katili ortaya çıkarın.
""")

define build.name = "ChristmasMystery"

## Ses Kanalları
define config.has_sound = True
define config.has_music = True
define config.has_voice = False

## 16-bit Pixel Art Keskinliği
define config.mipmap = False

## Diyalog Penceresi ve Geçişler
define config.window = "auto"
define config.enter_transition = dissolve
define config.exit_transition = dissolve
define config.intra_transition = dissolve
define config.after_load_transition = None
define config.end_game_transition = None
define config.window_show_transition = Dissolve(.2)
define config.window_hide_transition = Dissolve(.2)

## Varsayılan Tercihler ve Diyalog Geçmişi
default preferences.text_cps = 42
default preferences.afm_time = 15
define config.history_length = 250

## Kayıt Klasörü
define config.save_directory = "ChristmasMystery-1998"

## Ana Menü Müziği (.ogg öncelikli, yoksa .wav / .mp3 otomatik çözümlenir)
init python:
    for _ext in (".ogg", ".wav", ".mp3"):
        _menu_track = "audio/bgm/m1_winter_wind" + _ext
        if renpy.loadable(_menu_track):
            config.main_menu_music = _menu_track
            break

## Paketleme (Build Distributions) Kuralları
init python:
    build.classify('**~', None)
    build.classify('**.bak', None)
    build.classify('**/.**', None)
    build.classify('**/#**', None)
    build.classify('**/thumbs.db', None)
    build.classify('tools/**', None)
    build.classify('ASSETS_README.md', None)

    build.classify('game/**.png', 'archive')
    build.classify('game/**.jpg', 'archive')
    build.classify('game/**.ogg', 'archive')
    build.classify('game/**.mp3', 'archive')
    build.classify('game/**.wav', 'archive')
    build.classify('game/**.ttf', 'archive')
    build.classify('game/**.otf', 'archive')

    build.documentation('*.html')
    build.documentation('*.txt')
