## Christmas Mystery: The Last Midnight — Özel Dedektiflik Ekranları
## Yeni Oda Keşif Konsepti: Sol Dikey Envanter Kulesi, Sağ Dikey Oda & Soruşturma Kartı,
## Sol Üst Kar Taneli ANA GÖREV, Üst Orta Malikâne Arması, Sağ Üst Hilal Saat,
## Alt Sol Büyüteçli İpucu Kutusu ve Alt Sağ Tıklanabilir Kısayol Çubuğu

################################################################################
## 1. Oda Keşif Ekranı (room_exploration)
## Dönüş değerleri:
##   ("room", rid)
##   ("clue", cid)
##   ("ornament", "thomas")
##   ("screen", "inventory" | "suspects" | "accuse")
################################################################################

screen room_exploration():
    on "show" action Function(stop_skipping)
    $ room_info = ROOMS.get(current_room, ROOMS["salon"])
    $ hotspots = ROOM_HOTSPOTS.get(current_room, [])
    $ can_accuse_now = (len(collected_clues) >= 5 and len(questioned_suspects) >= 5)

    ## SOL ÜST KART: ANA GÖREV (Kar Tanesi İkonlu)
    frame:
        xpos 14
        ypos 12
        xsize 436
        ysize 108
        padding (2, 2)
        background Solid("#C89B6E")

        frame:
            xfill True
            yfill True
            padding (2, 2)
            background Solid("#2B2840")

            frame:
                xfill True
                yfill True
                padding (14, 10)
                background Solid("#141524EC")

                hbox:
                    spacing 12
                    xfill True
                    yfill True

                    add "ui_snowflake" yalign 0.0

                    vbox:
                        spacing 4
                        xfill True

                        text _("ANA GÖREV"):
                            size 15
                            color "#F0C97A"
                            bold True

                        add Solid("#6A1D2B") xsize 1.0 ysize 1

                        text "› " + get_main_objective():
                            size 14
                            color "#F4EFE6"
                            bold True

                        text "› Sorgulanan Şüpheli: {}/5".format(len(questioned_suspects)):
                            size 13
                            color "#C5CEDE"

    ## ÜST ORTA ARMA: MALİKÂNE SİLÜETİ
    add "ui_mansion_crest" xalign 0.5 ypos 12

    ## SAĞ ÜST KART: DİNAMİK SAAT (Hilal Ay İkonlu)
    frame:
        xalign 1.0
        xoffset -14
        ypos 12
        xsize 300
        ysize 78
        padding (2, 2)
        background Solid("#C89B6E")

        frame:
            xfill True
            yfill True
            padding (2, 2)
            background Solid("#2B2840")

            frame:
                xfill True
                yfill True
                padding (14, 10)
                background Solid("#141524EC")

                hbox:
                    spacing 12
                    yalign 0.5

                    add "ui_moon" yalign 0.5

                    vbox:
                        spacing 3
                        yalign 0.5

                        text "Gece Yarısına: " + get_time_left():
                            size 15
                            bold True
                            color "#F0C97A"

                        text "Saat: " + get_game_clock():
                            size 14
                            color "#F4EFE6"

    ## SOL DİKEY ENVANTER KULESİ (5 Kare Slot: 60x60)
    frame:
        xpos 14
        ypos 136
        xsize 142
        padding (2, 2)
        background Solid("#C89B6E")

        frame:
            xfill True
            padding (2, 2)
            background Solid("#2B2840")

            frame:
                xfill True
                padding (10, 10)
                background Solid("#141524EC")

                vbox:
                    spacing 7
                    xfill True

                    button:
                        action [Function(play_sfx_safe, "ui_click.ogg", 0.5), Return(("screen", "inventory"))]
                        xfill True
                        padding (2, 2)
                        idle_background None
                        hover_background Solid("#24263D")

                        vbox:
                            xalign 0.5
                            spacing 2
                            text _("ENVANTER"):
                                size 14
                                bold True
                                color "#F0C97A"
                                xalign 0.5
                            text "{}/5 Temel Kanıt".format(len(collected_clues)):
                                size 11
                                color "#C5CEDE"
                                xalign 0.5

                    add Solid("#6A1D2B") xsize 1.0 ysize 1

                    for cid in CLUE_ORDER:
                        $ cdata = CLUES[cid]
                        $ is_found = (cid in collected_clues)

                        if is_found:
                            button:
                                action [
                                    Function(play_sfx_safe, "ui_click.ogg", 0.5),
                                    SetVariable("selected_clue_id", cid),
                                    Return(("screen", "inventory"))
                                ]
                                xalign 0.5
                                xsize 60
                                ysize 60
                                padding (2, 2)
                                idle_background Solid("#C89B6E")
                                hover_background Solid("#F0C97A")

                                frame:
                                    xfill True
                                    yfill True
                                    padding (3, 3)
                                    background Solid("#1B1D30")
                                    add Transform(cdata["image"], xysize=(50, 50), fit="contain", nearest=True) xalign 0.5 yalign 0.5
                        else:
                            frame:
                                xalign 0.5
                                xsize 60
                                ysize 60
                                padding (2, 2)
                                background Solid("#302E47")

                                frame:
                                    xfill True
                                    yfill True
                                    padding (0, 0)
                                    background Solid("#0E101D")
                                    text "?" xalign 0.5 yalign 0.5 size 22 bold True color "#4D4B66"

    ## SAĞ DİKEY ODA & SORUŞTURMA KARTI
    frame:
        xalign 1.0
        xoffset -14
        ypos 102
        xsize 236
        padding (2, 2)
        background Solid("#C89B6E")

        frame:
            xfill True
            padding (2, 2)
            background Solid("#2B2840")

            frame:
                xfill True
                padding (12, 12)
                background Solid("#141524EC")

                vbox:
                    spacing 6
                    xfill True

                    ## Konum başlığı
                    hbox:
                        spacing 7
                        yalign 0.5
                        add "ui_pin" yalign 0.5
                        text room_info["name"]:
                            size 13
                            bold True
                            color "#F0C97A"
                            yalign 0.5

                    add Solid("#6A1D2B") xsize 1.0 ysize 1

                    ## 4 Oda Geçiş Butonu (Dikey — taşmadan temiz 38px)
                    vbox:
                        spacing 5
                        xfill True

                        for rid in ROOM_ORDER:
                            $ rdata = ROOMS[rid]
                            $ is_active = (rid == current_room)
                            button:
                                action [Function(play_sfx_safe, "ui_click.ogg", 0.5), Return(("room", rid))]
                                sensitive (not is_active)
                                xfill True
                                ysize 38
                                padding (10, 6)
                                idle_background Solid("#1C1E33")
                                hover_background Solid("#2B2F4D")
                                insensitive_background Solid("#6A1D2B")

                                hbox:
                                    spacing 9
                                    yalign 0.5
                                    add rdata["icon"] yalign 0.5
                                    text rdata["short_name"]:
                                        size 14
                                        bold is_active
                                        idle_color "#E2E6F2"
                                        hover_color "#F0C97A"
                                        insensitive_color "#F0C97A"
                                        yalign 0.5

                    add Solid("#C89B6E") xsize 1.0 ysize 1

                    ## 2 Dikey Soruşturma Aksiyon Butonu (Sorgula & Suçla!)
                    button:
                        action [Function(play_sfx_safe, "ui_click.ogg", 0.5), Return(("screen", "suspects"))]
                        xfill True
                        padding (12, 9)
                        idle_background Solid("#1E223A")
                        hover_background Solid("#32385C")

                        text "Sorgula ({}/5)".format(len(questioned_suspects)):
                            size 15
                            bold True
                            xalign 0.5
                            idle_color "#F4EFE6"
                            hover_color "#F0C97A"

                    button:
                        action [Function(play_sfx_safe, "ui_click.ogg", 0.5), Return(("screen", "accuse"))]
                        xfill True
                        padding (12, 9)
                        idle_background (Solid("#7A1E32") if can_accuse_now else Solid("#3E1A26"))
                        hover_background Solid("#9E2842")

                        if can_accuse_now:
                            text _("Suçla!"):
                                size 16
                                bold True
                                xalign 0.5
                                color "#F0C97A"
                        elif len(collected_clues) < 5:
                            text "Suçla! ({}/5)".format(len(collected_clues)):
                                size 15
                                bold True
                                xalign 0.5
                                color "#E5C59A"
                        else:
                            text "Suçla! (Sorgu {}/5)".format(len(questioned_suspects)):
                                size 14
                                bold True
                                xalign 0.5
                                color "#E5C59A"

    ## ODADAKİ TIKLANABİLİR ZORUNLU İPUCU HOTSPOT KARTLARI (Bakır-Altın + ◆ İşaretçi)
    for hs in hotspots:
        $ cid = hs["clue_id"]
        $ cdata = CLUES[cid]
        $ found = (cid in collected_clues)

        vbox:
            xpos hs["x"]
            ypos hs["y"]
            anchor (0.5, 0.5)
            spacing 2

            button:
                action [Function(play_sfx_safe, "ui_click.ogg", 0.5), Return(("clue", cid))]
                padding (2, 2)
                idle_background (Solid("#8FD19E") if found else Solid("#C89B6E"))
                hover_background Solid("#F0C97A")

                frame:
                    padding (2, 2)
                    background Solid("#2B2840")

                    frame:
                        padding (10, 8)
                        background (Solid("#10201EEB") if found else Solid("#141524EB"))

                        hbox:
                            spacing 10
                            yalign 0.5

                            frame:
                                xsize 48
                                ysize 48
                                padding (2, 2)
                                background Solid("#1D1F33")
                                add Transform(cdata["image"], xysize=(44, 44), fit="contain", nearest=True) xalign 0.5 yalign 0.5

                            vbox:
                                yalign 0.5
                                spacing 2
                                text cdata["title"]:
                                    size 14
                                    bold True
                                    color "#F4EFE6"
                                if found:
                                    text _("Bulundu ✓"):
                                        size 12
                                        bold True
                                        color "#8FD19E"
                                else:
                                    text _("İncele ▸"):
                                        size 12
                                        bold True
                                        color "#F0C97A"

            text "◆":
                xalign 0.5
                size 14
                color ("#8FD19E" if found else "#F0C97A")

    ## OPSİYONEL HATIRA HOTSPOT'U: THOMAS'IN SÜSÜ (1986) — YALNIZCA SALONDA
    if current_room == "salon":
        vbox:
            xpos 310
            ypos 370
            anchor (0.5, 0.5)
            spacing 2

            button:
                action [Function(play_sfx_safe, "ui_click.ogg", 0.5), Return(("ornament", "thomas"))]
                padding (2, 2)
                idle_background (Solid("#7D9E87") if thomas_ornament_seen else Solid("#C89B6E"))
                hover_background Solid("#F0C97A")

                frame:
                    padding (2, 2)
                    background Solid("#2B2840")

                    frame:
                        padding (10, 7)
                        background Solid("#141524EC")

                        hbox:
                            spacing 10
                            yalign 0.5

                            frame:
                                xsize 48
                                ysize 48
                                padding (2, 2)
                                background Solid("#1D1F33")
                                add Transform("images/clues/clue_thomas_on.png", xysize=(44, 44), fit="contain", nearest=True) xalign 0.5 yalign 0.5

                            vbox:
                                yalign 0.5
                                spacing 2
                                text _("✦ Thomas'ın Süsü (1986)"):
                                    size 14
                                    bold True
                                    color "#F4EFE6"
                                if thomas_ornament_seen:
                                    text _("Hatıra incelendi ✓"):
                                        size 12
                                        color "#8FD19E"
                                else:
                                    text _("Yılbaşı ağacını incele ▸"):
                                        size 12
                                        color "#F0C97A"

            text "◆":
                xalign 0.5
                size 14
                color ("#8FD19E" if thomas_ornament_seen else "#F0C97A")

    ## ALT SOL BÜYÜTEÇLİ İPUCU KUTUSU
    frame:
        xpos 14
        yalign 0.985
        xsize 650
        ysize 74
        padding (2, 2)
        background Solid("#C89B6E")

        frame:
            xfill True
            yfill True
            padding (2, 2)
            background Solid("#2B2840")

            frame:
                xfill True
                yfill True
                padding (14, 10)
                background Solid("#141524EC")

                hbox:
                    spacing 14
                    yalign 0.5
                    xfill True

                    add "ui_magnifier" yalign 0.5

                    text room_info["hint"]:
                        size 14
                        color "#F4EFE6"
                        line_spacing 3
                        yalign 0.5

    ## ALT SAĞ TIKLANABİLİR KISAYOL ÇUBUĞU
    frame:
        xalign 1.0
        xoffset -14
        yalign 0.985
        ysize 54
        padding (2, 2)
        background Solid("#C89B6E")

        frame:
            yfill True
            padding (2, 2)
            background Solid("#2B2840")

            frame:
                yfill True
                padding (12, 6)
                background Solid("#141524EC")

                hbox:
                    spacing 12
                    yalign 0.5

                    ## [Sol Tık] İncele (bilgi rozeti)
                    hbox:
                        spacing 5
                        yalign 0.5
                        frame:
                            padding (6, 3)
                            background Solid("#252740")
                            text _("Sol Tık") size 12 bold True color "#F0C97A"
                        text _("İncele") size 13 color "#D5DCE8" yalign 0.5

                    ## [E] Sorgula
                    button:
                        action [Function(play_sfx_safe, "ui_click.ogg", 0.5), Return(("screen", "suspects"))]
                        padding (4, 3)
                        idle_background None
                        hover_background Solid("#2A2D4A")
                        hbox:
                            spacing 5
                            yalign 0.5
                            frame:
                                padding (6, 3)
                                background Solid("#252740")
                                text "E" size 12 bold True color "#F0C97A"
                            text _("Sorgula") size 13 idle_color "#F4EFE6" hover_color "#F0C97A" yalign 0.5

                    ## [TAB] Envanter
                    button:
                        action [Function(play_sfx_safe, "ui_click.ogg", 0.5), Return(("screen", "inventory"))]
                        padding (4, 3)
                        idle_background None
                        hover_background Solid("#2A2D4A")
                        hbox:
                            spacing 5
                            yalign 0.5
                            frame:
                                padding (6, 3)
                                background Solid("#252740")
                                text "TAB" size 12 bold True color "#F0C97A"
                            text _("Envanter") size 13 idle_color "#F4EFE6" hover_color "#F0C97A" yalign 0.5

                    ## [F] Suçla
                    button:
                        action [Function(play_sfx_safe, "ui_click.ogg", 0.5), Return(("screen", "accuse"))]
                        padding (4, 3)
                        idle_background None
                        hover_background Solid("#6A1D2B")
                        hbox:
                            spacing 5
                            yalign 0.5
                            frame:
                                padding (6, 3)
                                background Solid("#6A1D2B")
                                text "F" size 12 bold True color "#F0C97A"
                            text _("Suçla") size 13 idle_color "#F4EFE6" hover_color "#F0C97A" yalign 0.5

                    ## [ESC] Menü
                    button:
                        action [Function(play_sfx_safe, "ui_click.ogg", 0.5), ShowMenu("save")]
                        padding (4, 3)
                        idle_background None
                        hover_background Solid("#2A2D4A")
                        hbox:
                            spacing 5
                            yalign 0.5
                            frame:
                                padding (6, 3)
                                background Solid("#252740")
                                text "ESC" size 12 bold True color "#F0C97A"
                            text _("Menü") size 13 idle_color "#F4EFE6" hover_color "#F0C97A" yalign 0.5

    ## KLAVYE KISAYOLLARI
    key "e" action [Function(play_sfx_safe, "ui_click.ogg", 0.5), Return(("screen", "suspects"))]
    key "E" action [Function(play_sfx_safe, "ui_click.ogg", 0.5), Return(("screen", "suspects"))]
    key "K_TAB" action [Function(play_sfx_safe, "ui_click.ogg", 0.5), Return(("screen", "inventory"))]
    key "f" action [Function(play_sfx_safe, "ui_click.ogg", 0.5), Return(("screen", "accuse"))]
    key "F" action [Function(play_sfx_safe, "ui_click.ogg", 0.5), Return(("screen", "accuse"))]

################################################################################
## 2. Envanter / İpucu Defteri Ekranı (inventory_screen)
################################################################################

screen inventory_screen():
    modal True
    zorder 120

    $ active_cid = selected_clue_id if (selected_clue_id in collected_clues) else (collected_clues[-1] if collected_clues else None)

    add Solid("#060912CC")

    frame:
        xalign 0.5
        yalign 0.5
        xsize 1068
        ysize 596
        padding (2, 2)
        background Solid("#C89B6E")

        frame:
            xfill True
            yfill True
            padding (2, 2)
            background Solid("#2B2840")

            frame:
                xfill True
                yfill True
                padding (26, 22)
                background Solid("#141524FA")

                vbox:
                    spacing 16
                    xfill True
                    yfill True

                    ## Başlık
                    fixed:
                        xfill True
                        ysize 52

                        vbox:
                            xalign 0.0
                            yalign 0.5
                            spacing 2
                            text _("İPUCU DEFTERİ"):
                                size 26
                                color "#F0C97A"
                                bold True
                            text "Toplanan Temel Kanıtlar: {} / 5".format(len(collected_clues)):
                                size 15
                                color "#A9B4C7"

                        textbutton _("✕"):
                            action [Function(play_sfx_safe, "ui_click.ogg", 0.5), Return("cancel")]
                            xalign 1.0
                            yalign 0.0
                            padding (12, 6)
                            idle_background Solid("#1C1E33")
                            hover_background Solid("#6A1D2B")
                            text_size 18
                            text_color "#F4EFE6"

                    add Solid("#6A1D2B") xsize 1.0 ysize 2

                    ## İçerik: Sol Liste + Sağ Detay Paneli
                    hbox:
                        spacing 22
                        xfill True
                        ysize 404

                        ## Sol Liste (5 İpucu)
                        vbox:
                            xsize 370
                            spacing 10

                            for cid in CLUE_ORDER:
                                $ cdata = CLUES[cid]
                                $ is_found = (cid in collected_clues)
                                $ is_selected = (cid == active_cid)

                                if is_found:
                                    button:
                                        action [Function(play_sfx_safe, "ui_click.ogg", 0.5), SetVariable("selected_clue_id", cid)]
                                        xfill True
                                        padding (12, 10)
                                        idle_background (Solid("#6A1D2B") if is_selected else Solid("#1B1D30"))
                                        hover_background (Solid("#8C2338") if is_selected else Solid("#2A2D4A"))

                                        hbox:
                                            spacing 12
                                            yalign 0.5
                                            add Transform(cdata["image"], xysize=(42, 42), fit="contain", nearest=True) yalign 0.5
                                            vbox:
                                                spacing 2
                                                yalign 0.5
                                                text cdata["title"]:
                                                    size 16
                                                    bold True
                                                    color ("#F0C97A" if is_selected else "#F4EFE6")
                                                text cdata["room_name"]:
                                                    size 12
                                                    color "#C5CEDE"
                                else:
                                    frame:
                                        xfill True
                                        padding (12, 10)
                                        background Solid("#101221")

                                        hbox:
                                            spacing 12
                                            yalign 0.5
                                            frame:
                                                xsize 42
                                                ysize 42
                                                background Solid("#1A1C30")
                                                text "?" xalign 0.5 yalign 0.5 size 20 bold True color "#5A657A"
                                            vbox:
                                                spacing 2
                                                yalign 0.5
                                                text _("???"):
                                                    size 16
                                                    bold True
                                                    color "#636E84"
                                                text "Kilitli — " + cdata["room_name"]:
                                                    size 12
                                                    color "#4E586C"

                        ## Sağ Büyük Önizleme ve Detay
                        frame:
                            xfill True
                            yfill True
                            padding (2, 2)
                            background Solid("#2B2840")

                            frame:
                                xfill True
                                yfill True
                                padding (22, 20)
                                background Solid("#1A1C30")

                                if active_cid is not None:
                                    $ ac = CLUES[active_cid]
                                    vbox:
                                        spacing 14
                                        xfill True

                                        hbox:
                                            spacing 20
                                            yalign 0.0

                                            frame:
                                                xsize 164
                                                ysize 164
                                                padding (2, 2)
                                                background Solid("#C89B6E")
                                                frame:
                                                    xfill True
                                                    yfill True
                                                    padding (6, 6)
                                                    background Solid("#101221")
                                                    add Transform(ac["image"], xysize=(144, 144), fit="contain", nearest=True) xalign 0.5 yalign 0.5

                                            vbox:
                                                spacing 8
                                                yalign 0.5
                                                text ac["title"]:
                                                    size 22
                                                    bold True
                                                    color "#F0C97A"
                                                text "Bulunduğu Yer: " + ac["room_name"]:
                                                    size 15
                                                    color "#C89B6E"
                                                text ac["short_desc"]:
                                                    size 16
                                                    italic True
                                                    color "#D5DCE8"

                                        add Solid("#2B2840") xsize 1.0 ysize 1

                                        text _("Dedektif Notu"):
                                            size 15
                                            bold True
                                            color "#F0C97A"

                                        text ac["detail_desc"]:
                                            size 18
                                            color "#F4EFE6"
                                            line_spacing 6
                                else:
                                    vbox:
                                        xalign 0.5
                                        yalign 0.5
                                        spacing 10
                                        text _("Henüz kanıt toplanmadı."):
                                            size 22
                                            bold True
                                            color "#F0C97A"
                                            xalign 0.5
                                        text _("Odaları dolaşarak parlak ipucu noktalarını inceleyin."):
                                            size 17
                                            color "#A9B4C7"
                                            xalign 0.5

                    ## Alt Çubuk
                    hbox:
                        xalign 0.5
                        textbutton _("Odaya Dön"):
                            action [Function(play_sfx_safe, "ui_click.ogg", 0.5), Return("cancel")]
                            xsize 220
                            padding (18, 10)
                            idle_background Solid("#6A1D2B")
                            hover_background Solid("#8C2338")
                            text_xalign 0.5
                            text_size 18
                            text_color "#F0C97A"
                            text_bold True

    key "game_menu" action Return("cancel")

################################################################################
## 3. Şüpheli Sorgulama Ekranı (suspects_screen)
## Seçilen şüphelinin id'sini veya vazgeçilirse "cancel" döndürür.
################################################################################

screen suspects_screen():
    modal True
    zorder 120

    add Solid("#060912CC")

    frame:
        xalign 0.5
        yalign 0.5
        xsize 1184
        ysize 624
        padding (2, 2)
        background Solid("#C89B6E")

        frame:
            xfill True
            yfill True
            padding (2, 2)
            background Solid("#2B2840")

            frame:
                xfill True
                yfill True
                padding (22, 20)
                background Solid("#141524FA")

                vbox:
                    spacing 14
                    xfill True
                    yfill True

                    fixed:
                        xfill True
                        ysize 52

                        vbox:
                            xalign 0.0
                            yalign 0.5
                            spacing 2
                            text _("ŞÜPHELİ SORGULAMA"):
                                size 26
                                color "#F0C97A"
                                bold True
                            text "Sorgulanan: {} / 5  •  İfadesini almak istediğiniz şüpheliye tıklayın.".format(len(questioned_suspects)):
                                size 15
                                color "#A9B4C7"

                        textbutton _("✕"):
                            action [Function(play_sfx_safe, "ui_click.ogg", 0.5), Return("cancel")]
                            xalign 1.0
                            yalign 0.0
                            padding (12, 6)
                            idle_background Solid("#1C1E33")
                            hover_background Solid("#6A1D2B")
                            text_size 18
                            text_color "#F4EFE6"

                    add Solid("#6A1D2B") xsize 1.0 ysize 2

                    ## 5 Şüpheli Kartı
                    hbox:
                        xalign 0.5
                        spacing 12

                        for sid in SUSPECT_ORDER:
                            $ sdata = SUSPECTS[sid]
                            $ is_done = (sid in questioned_suspects)

                            button:
                                action [Function(play_sfx_safe, "ui_click.ogg", 0.5), Return(sid)]
                                xsize 216
                                ysize 432
                                padding (2, 2)
                                idle_background (Solid("#8FD19E") if is_done else Solid("#C89B6E"))
                                hover_background Solid("#F0C97A")

                                frame:
                                    xfill True
                                    yfill True
                                    padding (10, 10)
                                    background Solid("#1A1C30")

                                    fixed:
                                        xfill True
                                        yfill True

                                        vbox:
                                            spacing 6
                                            xfill True

                                            frame:
                                                xfill True
                                                ysize 186
                                                padding (4, 4)
                                                background Solid("#0E101D")
                                                add Transform(sdata["image"], xysize=(178, 178), fit="contain", nearest=True) xalign 0.5 yalign 0.5

                                            text "{}, {}".format(sdata["name"], sdata["age"]):
                                                size 16
                                                bold True
                                                color "#F4EFE6"

                                            text sdata["role"]:
                                                size 13
                                                bold True
                                                color "#F0C97A"

                                            text sdata["summary"]:
                                                size 13
                                                color "#C5CEDE"
                                                line_spacing 2

                                        frame:
                                            xfill True
                                            yalign 1.0
                                            padding (8, 6)
                                            background (Solid("#1B3328") if is_done else Solid("#6A1D2B"))

                                            if is_done:
                                                text _("Sorgulandı ✓") xalign 0.5 size 14 bold True color "#8FD19E"
                                            else:
                                                text _("Sorgula ▸") xalign 0.5 size 14 bold True color "#F0C97A"

                    ## Alt Buton
                    hbox:
                        xalign 0.5
                        textbutton _("Odaya Dön"):
                            action [Function(play_sfx_safe, "ui_click.ogg", 0.5), Return("cancel")]
                            xsize 220
                            padding (18, 10)
                            idle_background Solid("#1E223A")
                            hover_background Solid("#6A1D2B")
                            text_xalign 0.5
                            text_size 18
                            text_idle_color "#F4EFE6"
                            text_hover_color "#F0C97A"

    key "game_menu" action Return("cancel")

################################################################################
## 4. Nihai Suçlama Ekranı (accusation_screen)
## Kural: 5/5 kanıt VE 5/5 sorgu tamamlanmadan kilitli; onaylanan şüphelinin id'sini veya "cancel" döndürür.
################################################################################

screen accusation_screen():
    modal True
    zorder 120

    $ can_accuse = (len(collected_clues) >= 5 and len(questioned_suspects) >= 5)

    add Solid("#09040AD9")

    frame:
        xalign 0.5
        yalign 0.5
        xsize 1184
        ysize 648
        padding (2, 2)
        background (Solid("#C89B6E") if can_accuse else Solid("#5A4A42"))

        frame:
            xfill True
            yfill True
            padding (2, 2)
            background Solid("#2B2840")

            frame:
                xfill True
                yfill True
                padding (22, 18)
                background Solid("#141524FA")

                vbox:
                    spacing 12
                    xfill True
                    yfill True

                    fixed:
                        xfill True
                        ysize 52

                        vbox:
                            xalign 0.0
                            yalign 0.5
                            spacing 2
                            text _("NİHAİ SUÇLAMA — KATİLİ AÇIKLA"):
                                size 25
                                color "#F0C97A"
                                bold True
                            text _("Aaron Northcutt'ı öldüren kişiyi seçin. Bu karar oyunun finalini belirleyecektir."):
                                size 15
                                color "#D5DCE8"

                        textbutton _("✕"):
                            action [Function(play_sfx_safe, "ui_click.ogg", 0.5), Return("cancel")]
                            xalign 1.0
                            yalign 0.0
                            padding (12, 6)
                            idle_background Solid("#1C1E33")
                            hover_background Solid("#6A1D2B")
                            text_size 18
                            text_color "#F4EFE6"

                    ## Kural: 5/5 Kanıt + 5/5 Sorgu Tamamlanmadan Suçlama Kilitli
                    if not can_accuse:
                        frame:
                            xfill True
                            padding (14, 9)
                            background Solid("#6A1D2BEE")

                            text "⚠ Son suçlama için 5 kanıtı topla ({}/5) ve 5 şüpheliyi de sorgula ({}/5).".format(len(collected_clues), len(questioned_suspects)):
                                size 15
                                bold True
                                color "#F0C97A"
                                xalign 0.5
                    else:
                        frame:
                            xfill True
                            padding (14, 9)
                            background Solid("#1B3328EE")

                            text _("✓ 5 kanıt ve 5 sorgu tamamlandı. Suçlamak istediğiniz şüpheliye tıklayın."):
                                size 15
                                bold True
                                color "#8FD19E"
                                xalign 0.5

                    ## 5 Şüpheli Suçlama Kartı
                    hbox:
                        xalign 0.5
                        spacing 12

                        for sid in SUSPECT_ORDER:
                            $ sdata = SUSPECTS[sid]
                            $ is_done = (sid in questioned_suspects)
                            $ confirm_msg = "Katilin " + sdata["name"] + " olduğundan emin misiniz?\n\nHerkes yemek salonunda toplanacak ve nihai yüzleşme başlayacaktır."

                            button:
                                action [
                                    Function(play_sfx_safe, "ui_click.ogg", 0.5),
                                    Confirm(confirm_msg, yes=Return(sid))
                                ]
                                sensitive can_accuse
                                xsize 216
                                ysize 404
                                padding (2, 2)
                                idle_background Solid("#6A1D2B")
                                hover_background Solid("#F0C97A")
                                insensitive_background Solid("#2A283E")

                                frame:
                                    xfill True
                                    yfill True
                                    padding (10, 10)
                                    background (Solid("#1A1C30") if can_accuse else Solid("#121322"))

                                    fixed:
                                        xfill True
                                        yfill True

                                        vbox:
                                            spacing 6
                                            xfill True

                                            frame:
                                                xfill True
                                                ysize 180
                                                padding (4, 4)
                                                background Solid("#0E101D")
                                                add Transform(sdata["image"], xysize=(172, 172), fit="contain", nearest=True) xalign 0.5 yalign 0.5

                                            text "{}, {}".format(sdata["name"], sdata["age"]):
                                                size 16
                                                bold True
                                                color ("#F4EFE6" if can_accuse else "#8A94A8")

                                            text sdata["role"]:
                                                size 13
                                                bold True
                                                color ("#F0C97A" if can_accuse else "#7A7366")

                                            if is_done:
                                                text _("İfadesi alındı ✓") size 13 color "#8FD19E"
                                            else:
                                                text _("Henüz sorgulanmadı") size 13 color "#C98A95"

                                        frame:
                                            xfill True
                                            yalign 1.0
                                            padding (8, 8)
                                            background (Solid("#6A1D2B") if can_accuse else Solid("#25273B"))
                                            if can_accuse:
                                                text _("SUÇLA") xalign 0.5 size 15 bold True color "#F0C97A"
                                            else:
                                                text "KİLİTLİ ({}/5 • {}/5)".format(len(collected_clues), len(questioned_suspects)) xalign 0.5 size 13 bold True color "#7A8499"

                    ## Alt Vazgeç Butonu
                    hbox:
                        xalign 0.5
                        textbutton _("Vazgeç"):
                            action [Function(play_sfx_safe, "ui_click.ogg", 0.5), Return("cancel")]
                            xsize 220
                            padding (18, 10)
                            idle_background Solid("#1E223A")
                            hover_background Solid("#2D3354")
                            text_xalign 0.5
                            text_size 18
                            text_color "#F4EFE6"

    key "game_menu" action Return("cancel")
