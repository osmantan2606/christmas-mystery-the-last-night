## Christmas Mystery: The Last Midnight — GUI Yapılandırması ve Renk Paleti
## Tema: Koyu Gece Laciverti (#0C1222), Antik Altın Çift Çerçeve (#C89B54 / #F0C97A), Bordo (#7A1E32)

init offset = -2

init python:
    gui.init(1280, 720)

define config.check_conflicting_properties = True

################################################################################
## Renk Paleti — Kış Noir & Gotik Malikâne
################################################################################

## Ana vurgu: antik altın
define gui.accent_color = '#C89B54'
## Boşta buton metni
define gui.idle_color = '#B8C2D4'
## Küçük / ikincil butonlar
define gui.idle_small_color = '#C5CEDE'
## Üzerine gelindiğinde: sıcak parlak altın
define gui.hover_color = '#F0C97A'
## Seçili öğe: krem-beyaz
define gui.selected_color = '#F4EFE6'
## Devre dışı öğe
define gui.insensitive_color = '#636D8288'

## Vurgu ve panel renkleri (özel ekranlar için ortak sabitler)
define gui.navy_deep = '#0C1222'
define gui.navy_panel = '#121B30'
define gui.navy_inner_border = '#26334D'
define gui.navy_hover = '#1E2B47'
define gui.burgundy = '#7A1E32'
define gui.burgundy_hover = '#9B2640'
define gui.gold = '#C89B54'
define gui.gold_bright = '#F0C97A'
define gui.cream = '#F4EFE6'
define gui.muted_text = '#A9B4C7'
define gui.success_green = '#8FD19E'

## Metin ve arayüz renkleri
define gui.muted_color = '#3A455C'
define gui.hover_muted_color = '#52607D'
define gui.text_color = '#F4EFE6'
define gui.interface_text_color = '#F4EFE6'

################################################################################
## Yazı Tipleri ve Boyutları (Tam Türkçe UTF-8 Desteği)
################################################################################

define gui.text_font = "DejaVuSans.ttf"
define gui.name_text_font = "DejaVuSans.ttf"
define gui.interface_text_font = "DejaVuSans.ttf"

define gui.text_size = 21
define gui.name_text_size = 22
define gui.interface_text_size = 20
define gui.label_text_size = 24
define gui.notify_text_size = 18
define gui.title_text_size = 46

################################################################################
## Ana Menü ve Oyun Menüleri
################################################################################

define gui.main_menu_background = "bg_menu"
define gui.game_menu_background = Solid("#0C1222")

################################################################################
## Diyalog Penceresi
################################################################################

define gui.textbox_height = 192
define gui.textbox_yalign = 1.0

define gui.name_xpos = 220
define gui.name_ypos = 14
define gui.name_xalign = 0.0
define gui.namebox_width = None
define gui.namebox_height = None
define gui.namebox_borders = Borders(12, 6, 12, 6)
define gui.namebox_tile = False

define gui.dialogue_xpos = 220
define gui.dialogue_ypos = 56
define gui.dialogue_width = 840
define gui.dialogue_text_xalign = 0.0

################################################################################
## Butonlar, Seçimler ve Kayıt Slotları
################################################################################

define gui.button_width = None
define gui.button_height = None
define gui.button_borders = Borders(10, 6, 10, 6)
define gui.button_tile = False
define gui.button_text_font = gui.interface_text_font
define gui.button_text_size = gui.interface_text_size
define gui.button_text_idle_color = gui.idle_color
define gui.button_text_hover_color = gui.hover_color
define gui.button_text_selected_color = gui.selected_color
define gui.button_text_insensitive_color = gui.insensitive_color
define gui.button_text_xalign = 0.0

define gui.choice_button_width = 820
define gui.choice_button_height = None
define gui.choice_button_text_size = 21
define gui.choice_button_text_xalign = 0.5
define gui.choice_spacing = 14

define gui.slot_button_width = 276
define gui.slot_button_height = 206
define gui.slot_button_text_size = 15
define gui.slot_button_text_xalign = 0.5
define gui.slot_spacing = 16

define config.thumbnail_width = 256
define config.thumbnail_height = 144

define gui.file_slot_cols = 3
define gui.file_slot_rows = 2

define gui.navigation_xpos = 36
define gui.navigation_spacing = 8
define gui.pref_spacing = 12
define gui.pref_button_spacing = 6
define gui.page_spacing = 8

define gui.bar_size = 16
define gui.scrollbar_size = 12
define gui.slider_size = 16

define gui.history_length = 250
define gui.history_height = None
define gui.history_spacing = 12
define gui.history_name_xpos = 180
define gui.history_name_ypos = 0
define gui.history_name_width = 170
define gui.history_name_xalign = 1.0
define gui.history_text_xpos = 200
define gui.history_text_ypos = 2
define gui.history_text_width = 680
define gui.history_text_xalign = 0.0

define gui.nvl_borders = Borders(0, 10, 0, 20)
define gui.language = "unicode"
