## Christmas Mystery: The Last Midnight — Standart Ren'Py 8 Ekranları
## Tema: Koyu Gece Laciverti (#0C1222), Antik Altın Çift Çerçeve (#C89B54 / #F0C97A), Bordo (#7A1E32)
## Tüm görsel kutular saf Solid/renkli stiller ile oluşturulmuştur (harici arayüz görseli yok).

init offset = -1

################################################################################
## Temel Stiller
################################################################################

style default:
    properties gui.text_properties()
    language gui.language

style input:
    properties gui.text_properties("input", accent=True)
    adjust_spacing False

style hyperlink_text:
    properties gui.text_properties("hyperlink", accent=True)
    hover_underline True

style gui_text:
    properties gui.text_properties("interface")

style button:
    background None
    foreground None
    padding (10, 6)

style button_text is gui_text:
    properties gui.text_properties("button")
    yalign 0.5

style radio_button is button:
    idle_background Solid("#121B30")
    hover_background Solid("#22314F")
    selected_idle_background Solid("#7A1E32")
    selected_hover_background Solid("#9B2640")
    insensitive_background Solid("#0C1222")
    foreground None
    padding (14, 8)

style check_button is radio_button

style radio_button_text is button_text:
    size 17
    idle_color "#C5CEDE"
    hover_color "#F0C97A"
    selected_idle_color "#F0C97A"
    selected_hover_color "#F0C97A"
    insensitive_color "#636D82"

style check_button_text is radio_button_text

style label_text is gui_text:
    properties gui.text_properties("label", accent=True)

style prompt_text is gui_text:
    properties gui.text_properties("prompt")

style bar:
    ysize gui.bar_size
    left_bar Solid("#C89B54")
    right_bar Solid("#1C273D")

style vbar:
    xsize gui.bar_size
    top_bar Solid("#1C273D")
    bottom_bar Solid("#C89B54")

style scrollbar:
    ysize gui.scrollbar_size
    base_bar Solid("#121B30")
    thumb Solid("#C89B54")

style vscrollbar:
    xsize gui.scrollbar_size
    base_bar Solid("#121B30")
    thumb Solid("#C89B54")

style slider:
    ysize gui.slider_size
    left_bar Solid("#C89B54")
    right_bar Solid("#1C273D")
    thumb Solid("#F0C97A", xsize=14, ysize=24)
    thumb_offset 7

style vslider:
    xsize gui.slider_size
    top_bar Solid("#1C273D")
    bottom_bar Solid("#C89B54")
    thumb Solid("#F0C97A", xsize=24, ysize=14)
    thumb_offset 7

style frame:
    padding (16, 16)
    background Solid("#0C1222EB")

################################################################################
## Diyalog Ekranı (Say — Sol Portreli Antik Altın Çift Çerçeveli Sohbet Kutusu)
################################################################################

screen say(who, what):
    style_prefix "say"

    window:
        id "window"
        xalign 0.5
        ypos 494
        xsize 1216
        ysize 196
        padding (2, 2)
        background Solid("#C89B54")

        frame:
            xfill True
            yfill True
            padding (2, 2)
            background Solid("#26334D")

            frame:
                xfill True
                yfill True
                padding (16, 10)
                background Solid("#0C1222F5")

                hbox:
                    spacing 18
                    xfill True
                    yfill True

                    ## SOLDA: Konuşan karakterin SideImage portre çerçevesi
                    if who is not None:
                        frame:
                            xsize 156
                            ysize 168
                            yalign 0.5
                            padding (2, 2)
                            background Solid("#C89B54")

                            frame:
                                xfill True
                                yfill True
                                padding (2, 2)
                                background Solid("#070B14")
                                add SideImage() xalign 0.5 yalign 0.5

                    ## SAĞDA: Konuşmacı adı + ayırıcı + diyalog metni
                    vbox:
                        xfill True
                        yfill True
                        spacing 7

                        if who is not None:
                            hbox:
                                spacing 10
                                yalign 0.5
                                frame:
                                    padding (14, 4)
                                    background Solid("#7A1E32F0")
                                    text who id "who":
                                        font gui.name_text_font
                                        size gui.name_text_size
                                        bold True

                            add Solid("#C89B54") xsize 1.0 ysize 1

                        text what id "what":
                            font gui.text_font
                            size gui.text_size
                            line_spacing 5

style window is default
style say_label is default
style say_dialogue is default
style say_thought is say_dialogue
style namebox is default

style say_label:
    properties gui.text_properties("name", accent=True)
    xalign 0.0
    yalign 0.5

style say_dialogue:
    properties gui.text_properties("dialogue")
    adjust_spacing False

################################################################################
## Metin Girişi Ekranı (Input)
################################################################################

screen input(prompt):
    style_prefix "input"

    window:
        xalign 0.5
        ypos 498
        xsize 1216
        ysize 192
        padding (2, 2)
        background Solid("#C89B54")

        frame:
            xfill True
            yfill True
            padding (2, 2)
            background Solid("#26334D")

            frame:
                xfill True
                yfill True
                padding (28, 24)
                background Solid("#0C1222F5")

                vbox:
                    spacing 12
                    text prompt style "input_prompt"
                    input id "input"

style input_prompt is default:
    color gui.gold_bright
    size gui.text_size

################################################################################
## Seçim Ekranı (Choice)
################################################################################

screen choice(items):
    style_prefix "choice"

    vbox:
        xalign 0.5
        yalign 0.42
        spacing gui.choice_spacing

        for i in items:
            button:
                action i.action
                xsize gui.choice_button_width
                padding (2, 2)
                idle_background Solid("#C89B54")
                hover_background Solid("#F0C97A")
                insensitive_background Solid("#26334D")

                frame:
                    xfill True
                    padding (22, 13)
                    background Solid("#0C1222F2")

                    hbox:
                        spacing 12
                        yalign 0.5
                        add Solid("#7A1E32") xsize 5 ysize 24 yalign 0.5
                        text i.caption:
                            font gui.interface_text_font
                            size gui.choice_button_text_size
                            idle_color "#F4EFE6"
                            hover_color "#F0C97A"
                            insensitive_color "#636D82"
                            yalign 0.5

style choice_vbox is vbox
style choice_button is button
style choice_button_text is button_text

################################################################################
## Hızlı Menü (Quick Menu — Türkçe)
################################################################################

screen quick_menu():
    zorder 100

    if quick_menu and not renpy.get_screen("room_exploration"):
        hbox:
            style_prefix "quick"
            xalign 0.5
            yalign 1.0
            yoffset -4
            spacing 18

            textbutton _("Geri") action Rollback()
            textbutton _("Geçmiş") action ShowMenu('history')
            textbutton _("Atla") action Skip() alternate Skip(fast=True, confirm=True)
            textbutton _("Oto") action Preference("auto-forward", "toggle")
            textbutton _("Kaydet") action ShowMenu('save')
            textbutton _("Hızlı Kayıt") action QuickSave()
            textbutton _("Hızlı Yükle") action QuickLoad()
            textbutton _("Ayarlar") action ShowMenu('preferences')

init python:
    config.overlay_screens.append("quick_menu")

default quick_menu = True

style quick_button is default:
    background None
    foreground None
    padding (6, 2)

style quick_button_text is button_text:
    size 14
    idle_color "#A9B4C7"
    hover_color "#F0C97A"
    selected_idle_color "#C89B54"
    selected_hover_color "#F0C97A"
    insensitive_color "#4B5568"

################################################################################
## Ana Menü (Main Menu)
################################################################################

screen main_menu():
    tag menu

    add "bg_menu"

    ## bg_menu.png sol alt ahşap-altın menü çerçevesinin (x=186..436, y=398..663) tam içine oturan
    ## Türkçe buton paneli (dış ahşap çerçeve ve altın köşeler görünür kalır, 4 İngilizce yazı kapanır)
    frame:
        xpos 198
        ypos 410
        xsize 228
        ysize 242
        padding (10, 10)
        background Solid("#3E2514")

        vbox:
            spacing 10
            xfill True

            frame:
                xsize 208
                ysize 48
                padding (2, 2)
                background Solid("#D4A359")
                textbutton _("Yeni Oyun"):
                    action Start()
                    style "main_menu_btn"

            frame:
                xsize 208
                ysize 48
                padding (2, 2)
                background Solid("#D4A359")
                textbutton _("Devam Et"):
                    action ShowMenu("load")
                    style "main_menu_btn"

            frame:
                xsize 208
                ysize 48
                padding (2, 2)
                background Solid("#D4A359")
                textbutton _("Ayarlar"):
                    action ShowMenu("preferences")
                    style "main_menu_btn"

            frame:
                xsize 208
                ysize 48
                padding (2, 2)
                background Solid("#D4A359")
                textbutton _("Çıkış"):
                    action Quit(confirm=False)
                    style "main_menu_btn"

    ## Sağ alt köşede zarif Hakkında ve sürüm rozeti
    hbox:
        xalign 0.985
        yalign 0.975
        spacing 10

        frame:
            padding (1, 1)
            background Solid("#C89B54")
            textbutton _("Hakkında"):
                action ShowMenu("about")
                padding (14, 6)
                idle_background Solid("#0C1222D9")
                hover_background Solid("#7A1E32F5")
                text_size 15
                text_idle_color "#F0C97A"
                text_hover_color "#F4EFE6"
                text_bold True

        frame:
            padding (12, 7)
            background Solid("#0C1222B8")
            text _("v[config.version]"):
                size 14
                color "#C5CEDE"

style main_menu_btn is button:
    xfill True
    yfill True
    padding (8, 4)
    idle_background Solid("#53341D")
    hover_background Solid("#7A1E32")
    insensitive_background Solid("#362213")

style main_menu_btn_text is button_text:
    size 20
    bold True
    idle_color "#F7EAD2"
    hover_color "#F5D08A"
    insensitive_color "#8A7A68"
    xalign 0.5
    yalign 0.5

################################################################################
## Gezinme (Navigation) ve Oyun Menü Şablonu (Game Menu)
################################################################################

screen navigation():
    vbox:
        style_prefix "navigation"
        xpos gui.navigation_xpos
        ypos 140
        spacing gui.navigation_spacing

        if main_menu:
            textbutton _("Yeni Oyun") action Start()
        else:
            textbutton _("Geçmiş") action ShowMenu("history")
            textbutton _("Kaydet") action ShowMenu("save")

        textbutton _("Yükle") action ShowMenu("load")
        textbutton _("Ayarlar") action ShowMenu("preferences")
        textbutton _("Hakkında") action ShowMenu("about")
        textbutton _("Yardım") action ShowMenu("help")

        if not main_menu:
            null height 10
            textbutton _("Ana Menü") action MainMenu()

        textbutton _("Çıkış") action Quit(confirm=not main_menu)

style navigation_button is button:
    xsize 220
    padding (16, 10)
    idle_background Solid("#121B30CC")
    hover_background Solid("#7A1E32F0")
    selected_idle_background Solid("#7A1E32F5")
    selected_hover_background Solid("#9B2640F5")
    insensitive_background Solid("#0C1222AA")

style navigation_button_text is button_text:
    size 19
    idle_color "#D5DCE8"
    hover_color "#F0C97A"
    selected_idle_color "#F0C97A"
    selected_hover_color "#F0C97A"

screen game_menu(title, scroll=None, yinitial=0.0, spacing=0):
    style_prefix "game_menu"

    add Solid("#0C1222")

    ## Sol yan panel
    frame:
        xalign 0.0
        yfill True
        xsize 292
        background Solid("#0F172A")
        padding (0, 0)

        add Solid("#C89B54") xsize 2 ysize 1.0 xalign 1.0
        add Solid("#26334D") xsize 1 ysize 1.0 xalign 1.0 xoffset -4

        vbox:
            xpos 36
            ypos 42
            spacing 4
            text _("CHRISTMAS MYSTERY"):
                size 18
                color "#F0C97A"
                bold True
            text _("The Last Midnight"):
                size 14
                color "#A9B4C7"
                italic True

    use navigation

    ## Alt "Dön" butonu
    textbutton _("← Dön"):
        action Return()
        xpos 36
        yalign 0.94
        xsize 220
        padding (16, 10)
        idle_background Solid("#1C273D")
        hover_background Solid("#7A1E32")
        text_size 19
        text_idle_color "#F4EFE6"
        text_hover_color "#F0C97A"

    ## Sağ içerik alanı (antik altın çift çerçeveli)
    frame:
        xpos 324
        ypos 34
        xsize 922
        ysize 652
        padding (2, 2)
        background Solid("#C89B54")

        frame:
            xfill True
            yfill True
            padding (2, 2)
            background Solid("#26334D")

            frame:
                xfill True
                yfill True
                background Solid("#121B30F2")
                padding (30, 24)

                vbox:
                    spacing 16
                    xfill True
                    yfill True

                    text title:
                        size 30
                        color "#F0C97A"
                        bold True
                    add Solid("#7A1E32") xsize 1.0 ysize 2

                    if scroll == "viewport":
                        viewport:
                            yinitial yinitial
                            scrollbars "vertical"
                            mousewheel True
                            draggable True
                            pagekeys True
                            xfill True
                            yfill True

                            vbox:
                                spacing spacing
                                xfill True
                                transclude

                    elif scroll == "vpgrid":
                        vpgrid:
                            cols 1
                            yinitial yinitial
                            scrollbars "vertical"
                            mousewheel True
                            draggable True
                            pagekeys True
                            xfill True
                            yfill True
                            spacing spacing
                            transclude
                    else:
                        transclude

    if main_menu:
        key "game_menu" action ShowMenu("main_menu")
    else:
        key "game_menu" action Return()

################################################################################
## Hakkında (About)
################################################################################

screen about():
    tag menu

    use game_menu(_("Hakkında"), scroll="viewport", spacing=14):
        text "[config.name!t]":
            size 26
            color "#F0C97A"
            bold True

        text _("Sürüm [config.version!t]"):
            size 18
            color "#A9B4C7"

        if gui.about:
            text "[gui.about!t]":
                size 19
                color "#F4EFE6"
                line_spacing 6

        add Solid("#26334D") xsize 1.0 ysize 1

        text _("Ren'Py [renpy.version_only] oyun motoru ile hazırlanmıştır."):
            size 16
            color "#A9B4C7"

        text _("Tamamen çevrimdışı çalışır; Türkçe karakter destekli yerleşik yazı tipi kullanır."):
            size 16
            color "#A9B4C7"

################################################################################
## Kaydet / Yükle (Save / Load / File Slots)
################################################################################

screen save():
    tag menu
    use file_slots(_("Kaydet"))

screen load():
    tag menu
    use file_slots(_("Yükle"))

screen file_slots(title):
    use game_menu(title):
        vbox:
            spacing 16
            xfill True
            yfill True

            ## Sayfa başlığı
            text FilePageName(auto=_("Otomatik Kayıtlar"), quick=_("Hızlı Kayıtlar")):
                size 20
                color "#C89B54"
                bold True
                xalign 0.5

            ## 3x2 kayıt yuvası ızgarası
            grid gui.file_slot_cols gui.file_slot_rows:
                xalign 0.5
                spacing gui.slot_spacing

                for i in range(gui.file_slot_cols * gui.file_slot_rows):
                    $ slot = i + 1

                    button:
                        action FileAction(slot)
                        xsize gui.slot_button_width
                        ysize gui.slot_button_height
                        padding (10, 10)
                        idle_background Solid("#0C1222EE")
                        hover_background Solid("#7A1E32EE")

                        vbox:
                            spacing 6
                            xfill True

                            frame:
                                xsize 256
                                ysize 144
                                xalign 0.5
                                padding (0, 0)
                                background Solid("#1B263B")
                                add FileScreenshot(slot) xalign 0.5 yalign 0.5

                            text FileTime(slot, format=_("{#file_time}%d.%m.%Y %H:%M"), empty=_("Boş Yuva")):
                                size 14
                                color "#F4EFE6"
                                xalign 0.5

                            text FileSaveName(slot):
                                size 13
                                color "#F0C97A"
                                xalign 0.5

                        key "save_delete" action FileDelete(slot)

            ## Sayfa gezinti butonları
            hbox:
                xalign 0.5
                spacing 10

                textbutton _("<"):
                    action FilePagePrevious()
                    style "page_btn"

                if config.has_autosave:
                    textbutton _("Oto"):
                        action FilePage("auto")
                        style "page_btn"

                if config.has_quicksave:
                    textbutton _("Hızlı"):
                        action FilePage("quick")
                        style "page_btn"

                for page in range(1, 6):
                    textbutton "[page]":
                        action FilePage(page)
                        style "page_btn"

                textbutton _(">"):
                    action FilePageNext()
                    style "page_btn"

style page_btn is button:
    padding (12, 6)
    idle_background Solid("#0C1222")
    hover_background Solid("#7A1E32")
    selected_idle_background Solid("#7A1E32")
    selected_hover_background Solid("#9B2640")
    insensitive_background Solid("#0C1222AA")

style page_btn_text is button_text:
    size 16
    idle_color "#C5CEDE"
    hover_color "#F0C97A"
    selected_idle_color "#F0C97A"
    selected_hover_color "#F0C97A"

################################################################################
## Ayarlar (Preferences)
################################################################################

screen preferences():
    tag menu

    use game_menu(_("Ayarlar"), scroll="viewport", spacing=20):

        ## Ekran ve Atlama Seçenekleri
        hbox:
            spacing 40
            xfill True

            if renpy.variant("pc") or renpy.variant("web"):
                vbox:
                    spacing 8
                    label _("Ekran Modu")
                    hbox:
                        spacing 10
                        textbutton _("Pencere"):
                            action Preference("display", "window")
                            style "pref_choice_btn"
                        textbutton _("Tam Ekran"):
                            action Preference("display", "fullscreen")
                            style "pref_choice_btn"

            vbox:
                spacing 8
                label _("Atlama Seçenekleri")
                hbox:
                    spacing 10
                    textbutton _("Okunmamış Metin"):
                        action Preference("skip", "toggle")
                        style "pref_choice_btn"
                    textbutton _("Seçimlerden Sonra"):
                        action Preference("after choices", "toggle")
                        style "pref_choice_btn"
                    textbutton _("Geçişler"):
                        action InvertSelected(Preference("transitions", "toggle"))
                        style "pref_choice_btn"

        add Solid("#26334D") xsize 1.0 ysize 1

        ## Metin ve Otomatik İlerleme Sürgüleri
        hbox:
            spacing 40
            xfill True

            vbox:
                spacing 10
                xsize 390
                label _("Metin Hızı")
                bar value Preference("text speed") xsize 380 style "slider"

            vbox:
                spacing 10
                xsize 390
                label _("Otomatik İlerleme Süresi")
                bar value Preference("auto-forward time") xsize 380 style "slider"

        add Solid("#26334D") xsize 1.0 ysize 1

        ## Ses Sürgüleri (Müzik, Ses Efektleri, Ambiyans)
        vbox:
            spacing 16
            xfill True

            if config.has_music:
                vbox:
                    spacing 6
                    label _("Müzik Seviyesi")
                    bar value Preference("music volume") xsize 540 style "slider"

            if config.has_sound:
                vbox:
                    spacing 6
                    label _("Ses Efektleri Seviyesi")
                    bar value Preference("sound volume") xsize 540 style "slider"

            vbox:
                spacing 6
                label _("Ambiyans Ses Seviyesi")
                bar value Preference("mixer ambience volume") xsize 540 style "slider"

            if config.has_music or config.has_sound:
                null height 6
                textbutton _("Tüm Sesleri Kapat"):
                    action Preference("all mute", "toggle")
                    style "pref_choice_btn"

style pref_choice_btn is button:
    padding (14, 8)
    idle_background Solid("#0C1222")
    hover_background Solid("#22314F")
    selected_idle_background Solid("#7A1E32")
    selected_hover_background Solid("#9B2640")
    insensitive_background Solid("#0C1222AA")
    foreground None

style pref_choice_btn_text is button_text:
    size 17
    idle_color "#C5CEDE"
    hover_color "#F0C97A"
    selected_idle_color "#F0C97A"
    selected_hover_color "#F0C97A"

################################################################################
## Diyalog Geçmişi (History)
################################################################################

screen history():
    tag menu
    predict False

    use game_menu(_("Diyalog Geçmişi"), scroll="viewport", yinitial=1.0, spacing=12):
        for h in _history_list:
            frame:
                xfill True
                padding (16, 12)
                background Solid("#0C1222CC")

                vbox:
                    spacing 4
                    xfill True
                    if h.who:
                        text h.who:
                            size 19
                            bold True
                            if "color" in h.who_args:
                                color h.who_args["color"]
                            else:
                                color "#F0C97A"
                    $ what = renpy.filter_text_tags(h.what, allow=gui.history_allow_tags)
                    text what:
                        size 18
                        color "#F4EFE6"
                        line_spacing 4

        if not _history_list:
            text _("Henüz diyalog geçmişi yok."):
                size 19
                color "#A9B4C7"

define gui.history_allow_tags = { "alt", "noalt", "rt", "rb", "art" }

################################################################################
## Yardım (Help)
################################################################################

screen help():
    tag menu

    use game_menu(_("Yardım"), scroll="viewport", spacing=14):
        label _("Fare Kontrolleri")
        vbox:
            spacing 6
            text _("• Sol Tık: Diyalog ilerletme, ipucu inceleme ve seçim yapma.") size 18 color "#F4EFE6"
            text _("• Sağ Tık: Oyun menüsünü açar veya geri döner.") size 18 color "#F4EFE6"
            text _("• Fare Tekerleği Yukarı: Önceki diyaloglara geri döner.") size 18 color "#F4EFE6"

        add Solid("#26334D") xsize 1.0 ysize 1

        label _("Klavye Kısayolları")
        vbox:
            spacing 6
            text _("• Boşluk / Enter: Diyalog ilerletme ve onaylama.") size 18 color "#F4EFE6"
            text _("• ESC: Oyun menüsünü açar.") size 18 color "#F4EFE6"
            text _("• Ctrl (Basılı): Diyalogları hızlı atlar.") size 18 color "#F4EFE6"
            text _("• Tab: Atlama modunu açar / kapatır.") size 18 color "#F4EFE6"
            text _("• H: Diyalog penceresini gizler / gösterir.") size 18 color "#F4EFE6"
            text _("• F: Tam ekran / pencere geçişi.") size 18 color "#F4EFE6"

        add Solid("#26334D") xsize 1.0 ysize 1

        label _("Nasıl Oynanır?")
        text _("Salon, Çalışma Odası, Kütüphane ve Bahçe arasında geçiş yaparak 5 temel kanıtı toplayın. Sağ panelden veya 'E' tuşuyla 5 şüpheliyi sorgulayın, sol envanter kulesinden kanıtlarınızı inceleyin. 5 kanıt ve 5 sorgu tamamlandığında 'Suçla!' butonundan katili açıklayın."):
            size 18
            color "#E8DFD1"
            line_spacing 5

################################################################################
## Onay Penceresi (Confirm)
################################################################################

screen confirm(message, yes_action, no_action):
    modal True
    zorder 200

    add Solid("#060912CC")

    frame:
        xalign 0.5
        yalign 0.5
        xsize 560
        padding (2, 2)
        background Solid("#C89B54")

        frame:
            xfill True
            padding (2, 2)
            background Solid("#26334D")

            frame:
                xfill True
                padding (34, 28)
                background Solid("#0C1222FA")

                vbox:
                    xalign 0.5
                    spacing 24

                    text _(message):
                        size 21
                        color "#F4EFE6"
                        text_align 0.5
                        xalign 0.5
                        line_spacing 5

                    hbox:
                        xalign 0.5
                        spacing 28

                        textbutton _("Evet"):
                            action yes_action
                            xsize 140
                            padding (16, 10)
                            idle_background Solid("#7A1E32")
                            hover_background Solid("#9B2640")
                            text_xalign 0.5
                            text_color "#F0C97A"
                            text_bold True

                        textbutton _("Hayır"):
                            action no_action
                            xsize 140
                            padding (16, 10)
                            idle_background Solid("#1C273D")
                            hover_background Solid("#2A3B5C")
                            text_xalign 0.5
                            text_color "#F4EFE6"

    key "game_menu" action no_action

################################################################################
## Atlama Göstergesi (Skip Indicator)
################################################################################

screen skip_indicator():
    zorder 100

    button:
        xalign 0.96
        ypos 452
        action Function(stop_skipping)
        padding (2, 2)
        idle_background Solid("#C89B54")
        hover_background Solid("#F0C97A")

        frame:
            padding (14, 7)
            background Solid("#7A1E32EB")

            hbox:
                spacing 6
                text _("Atlanıyor"):
                    size 15
                    color "#F0C97A"
                    bold True
                text "▸" at delayed_blink(0.0, 1.0) size 15 color "#F0C97A"
                text "▸" at delayed_blink(0.2, 1.0) size 15 color "#F0C97A"
                text "▸" at delayed_blink(0.4, 1.0) size 15 color "#F0C97A"

transform delayed_blink(delay, cycle):
    alpha .5
    pause delay
    block:
        linear .2 alpha 1.0
        pause .2
        linear .2 alpha 0.5
        pause (cycle - .4)
        repeat

################################################################################
## Bildirim Bandı (Notify — Yalnızca Üstte Şık Bakır-Altın Rozet)
################################################################################

screen notify(message):
    zorder 250

    frame at notify_appear:
        xalign 0.5
        ypos 56
        padding (2, 2)
        background Solid("#C89B6E")

        frame:
            padding (2, 2)
            background Solid("#2B2840")

            frame:
                padding (24, 10)
                background Solid("#141524F5")
                text "[message!tq]":
                    size 17
                    color "#F0C97A"
                    bold True

    timer 3.5 action Hide('notify')

transform notify_appear:
    on show:
        alpha 0.0
        linear .25 alpha 1.0
    on hide:
        linear .4 alpha 0.0
