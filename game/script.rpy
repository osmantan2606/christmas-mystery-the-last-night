# ==============================================================================
# Christmas Mystery: The Last Midnight
# Ana Hikâye Akışı, Keşif Döngüsü, İpucu İncelemeleri ve 5 Final
# ==============================================================================

label start:
    $ reset_game_state()
    $ play_bgm_safe("m1_winter_wind.ogg", fadein=1.5, fadeout=1.0, volume=0.7)
    $ play_ambience_safe("blizzard_muffled.ogg", fadein=1.5, fadeout=1.0, volume=0.35)

    scene bg_giris with fade

    "{b}31 Aralık 1998 — Saat 23.00{/b}"
    "Yılın son saatinde, şiddetli bir kar fırtınası kasabayı ve tepeye kurulmuş Northcutt Malikânesi'ni dış dünyadan koparmıştı."
    "Ana yol karla kapandı; destek ekibi gece yarısından önce tepeye ulaşamayacak. İçeride ise az önce işlenmiş bir cinayet var."

    devin "Saat tam 23.00... Fırtına ana yolu kapatmadan yetişebildim, ama destek ekibi gece yarısından önce burada olamayacak. Malikâneden saat 22.49'da gelen o ihbar hâlâ kulağımda."

    $ play_sfx_safe("door_creak.ogg", volume=0.85)

    "Ağır meşe kapı gıcırdayarak aralandı. Eşikte, yüzü solgun ama bakışları ürkütücü derecede dingin bir kadın duruyordu."

    margaret "Dedektif Devin... Sonunda geldiniz. Destek ekibi yolda kalmış, buraya yalnızca siz yetişebildiniz."
    devin "İhbarı saat 22.49'da siz yaptınız, değil mi? İçeride tam olarak ne oldu?"
    margaret "Ben Margaret, malikânenin hizmetçisiyim. Saat {b}22.38 ile 22.43{/b} arasında bütün evin ışıkları kesildi. Saat {b}22.46{/b}'da çalışma alanına girdiğimde... Bay Northcutt'ı yerde hareketsiz buldum."
    margaret "Dr. Samuel saat {b}22.48{/b}'de öldüğünü doğruladı, hemen ardından sizi aradık. Bu fırtınada kimse evden çıkamadı, Dedektif. Buyurun, herkes salonda sizi bekliyor."

    scene bg_salon with dissolve
    $ play_bgm_safe("m2_gothic_piano.ogg", fadein=1.5, fadeout=1.0, volume=0.6)
    $ play_ambience_safe("fireplace.ogg", fadein=1.2, fadeout=1.0, volume=0.35)

    "Şöminede çıtırdayan ateşin kehribar ışığı, yüksek tavanlı salonun ahşap duvarlarına ve süslenmiş yılbaşı ağacına uzun gölgeler düşürüyordu."
    "Salonda beş kişi vardı — ve hiçbiri diğerinin gözlerine bakmıyordu."

    "Şöminenin yanında kusursuz duruşuyla dikilen, on iki yıldır bu eve hizmet eden uşak {b}Edward{/b}; koyu kırmızı atkısına sıkıca sarınmış, ailenin gergin mirasçısı yeğen {b}Eleanor Northcutt{/b}; koyu paltolu {b}Victor{/b}; gözlüğünü silen aile doktoru {b}Dr. Samuel{/b}; ve kapının yanında sessizce bekleyen hizmetçi {b}Margaret{/b}."

    devin "Önce cesedi görmem gerekiyor. Bana çalışma odasını gösterin."

    $ play_sfx_safe("footstep_wood.ogg", volume=0.8)
    scene bg_calisma with dissolve
    $ play_ambience_safe("clock_ticking.ogg", fadein=1.0, fadeout=0.8, volume=0.35)

    "Çalışma odasına geçtik. Ağır meşe masanın yanındaki koltukta Aaron Northcutt hareketsiz kalmıştı."
    "Göğsünde tek bir kurşun yarası vardı. Pencere içeriden sıkıca kilitliydi; kapıda hiçbir zorlama izi yoktu."

    samuel "Saat 22.48'de nabzına baktım, Dedektif; maalesef kurtarılamazdı. Aaron vurulmuş. Dışarıdaki fırtına o kadar şiddetliydi ki silah sesi rüzgârın içinde kaybolmuş olmalı."

    "Aaron'ın hemen yanındaki halının üzerinde, camı çatlamış altın bir cep saati parlıyordu."

    $ play_sfx_safe("suspense_sting.ogg", volume=0.75)

    devin "(Saat tam {b}22.40{/b}'ta durmuş... Malikânedeki 22.38–22.43 elektrik kesintisinin tam ortasında.)"
    devin "Pencere içeriden kilitli, kapıda zorlama yok. Fırtına yüzünden kimse dışarı çıkamadığına göre, katil şu an bu evin içindeki beş kişiden biri."

    edward "İzninizle, Dedektif. On iki yıldır bu eve hizmet ediyorum. Saat 22.38'de elektrik kesildiğinde bahçedeki jeneratör odasındaydım; fırtına yüzünden sigortanın attığını düşündüm, 22.43'te ışıkları yeniden devreye aldım."
    edward "İçeri döndüğümde Bay Northcutt çoktan vurulmuştu. Size elimizden gelen her yardımı göstermeye hazırız."
    devin "Anlıyorum, Edward. Destek ekibi gece yarısı ulaşana kadar kimse malikâneden ayrılmasın. Her odayı tek tek inceleyeceğim ve beşinizle de ayrı ayrı konuşacağım."

    devin "(On iki yıl önce, tam 31 Aralık 1986 yılbaşı gecesi başlayan bir hikâye bu geceye uzanıyor gibi. Tüm temel kanıtları toplamalı, beş şüphelinin de ifadesini almalı ve gece yarısı gelmeden katili ortaya çıkarmalıyım.)"

    $ current_room = "calisma"
    jump exploration_loop


# ==============================================================================
# ANA KEŞİF DÖNGÜSÜ
# ==============================================================================

label exploration_loop:
    $ needs_room_refresh = True

    while True:
        if needs_room_refresh:
            if current_room == "salon":
                scene bg_salon with dissolve
            elif current_room == "calisma":
                scene bg_calisma with dissolve
            elif current_room == "kutuphane":
                scene bg_kutuphane with dissolve
            elif current_room == "bahce":
                scene bg_bahce with dissolve
            else:
                scene expression ROOMS[current_room]["bg"] with dissolve

            $ play_bgm_safe("m2_gothic_piano.ogg", fadein=1.0, fadeout=1.0, volume=0.55)
            $ play_ambience_safe(ROOMS[current_room]["ambience"], fadein=1.0, fadeout=1.0, volume=0.35)
            $ needs_room_refresh = False

        $ stop_skipping()
        call screen room_exploration
        $ action_result = _return

        if not isinstance(action_result, tuple) or len(action_result) < 2:
            $ needs_room_refresh = False
        elif action_result[0] == "room":
            $ target_room = action_result[1]
            if target_room in ROOMS and target_room != current_room:
                $ play_sfx_safe(ROOMS[target_room]["footstep"], volume=0.85)
                $ current_room = target_room
                $ needs_room_refresh = True
        elif action_result[0] == "clue":
            $ target_clue = action_result[1]
            if target_clue in CLUES:
                call inspect_clue(target_clue) from _call_inspect_clue
        elif action_result[0] == "ornament":
            call inspect_thomas_ornament from _call_inspect_thomas_ornament
        elif action_result[0] == "screen":
            $ target_screen = action_result[1]
            if target_screen == "inventory":
                $ play_sfx_safe("paper_rustle.ogg", volume=0.8)
                call screen inventory_screen
            elif target_screen == "suspects":
                call screen suspects_screen
                $ chosen_suspect = _return
                if isinstance(chosen_suspect, str) and chosen_suspect in SUSPECTS:
                    if chosen_suspect == "edward":
                        call interrogate_edward from _call_interrogate_edward
                    elif chosen_suspect == "eleanor":
                        call interrogate_eleanor from _call_interrogate_eleanor
                    elif chosen_suspect == "victor":
                        call interrogate_victor from _call_interrogate_victor
                    elif chosen_suspect == "samuel":
                        call interrogate_samuel from _call_interrogate_samuel
                    elif chosen_suspect == "margaret":
                        call interrogate_margaret from _call_interrogate_margaret
                    $ needs_room_refresh = True
            elif target_screen == "accuse":
                call screen accusation_screen
                $ chosen_accused = _return
                if isinstance(chosen_accused, str) and chosen_accused in SUSPECTS:
                    $ accused_suspect = chosen_accused
                    jump final_confrontation


# ==============================================================================
# OPSİYONEL SALON İNCELEMESİ: THOMAS'IN SÜSÜ (1986)
# ==============================================================================

label inspect_thomas_ornament:
    $ stop_skipping()
    if not thomas_ornament_seen:
        $ play_sfx_safe("paper_rustle.ogg", volume=0.6)
        show clue_thomas_on at center_ornament with dissolve
        "Salonun köşesindeki yılbaşı ağacının dalları arasında, kırmızı kurdeleyle asılmış eski bir pirinç madalyon süs duruyor. Ön yüzünde gülümseyen genç bir çocuğun siyah-beyaz fotoğrafı var."
        hide clue_thomas_on
        show clue_thomas_arka at center_ornament with dissolve
        devin "Süsü çevirince arka yüzünde özenle kazınmış tek bir satır görünüyor: {b}'Thomas, 31.12.1986'{/b}..."
        devin "On iki yıl önce, tam bir yılbaşı gecesi fabrika yangınında ölen on yedi yaşındaki çocuğun adı. Margaret her yılbaşı gecesi oğlunun hatırasını bu ağaca sessizce asmış."
        "Süs, şöminenin sıcak ışığında hafifçe parlıyor; sanki o gece kilitli kalan kapının sessiz tanığı gibi."
        hide clue_thomas_arka with dissolve
        $ thomas_ornament_seen = True
    else:
        show clue_thomas_on at center_ornament with dissolve
        devin "Yılbaşı ağacının dalında sessizce asılı duran eski süs — ön yüzünde Thomas'ın gülümseyen fotoğrafı, arkasında {i}'Thomas, 31.12.1986'{/i} yazılı. Margaret oğlunu hiç unutmamış."
        hide clue_thomas_on with dissolve

    return


# ==============================================================================
# İPUCU İNCELEME SAHNELERİ
# ==============================================================================

label inspect_clue(cid):
    $ stop_skipping()
    if cid == "saat":
        if "saat" not in collected_clues:
            $ play_sfx_safe("clue_important.ogg", volume=0.9)
            devin "Aaron'ın cesedinin hemen yanındaki altın cep saatini dikkatlice inceliyorum."
            devin "Camı düşmenin etkisiyle çatlamış, ibreler tam {b}22.40{/b}'ta kilitlenip kalmış — yani 22.38–22.43 arasındaki elektrik kesintisinin tam ortasında."
            devin "Tek başına kesin tıbbi ölüm saati sayılmasa da çok güçlü bir zaman ipucu. Kapağın içinde silik bir tarih kazılı: {i}31.12.1986{/i}."
            $ add_clue("saat")
        else:
            devin "22.40'ta durmuş kırık cep saati. Elektrik kesintisi aralığında yaşanan saldırıya işaret eden güçlü bir kanıt."

    elif cid == "iplik":
        if "iplik" not in collected_clues:
            $ play_sfx_safe("paper_rustle.ogg", volume=0.8)
            devin "Çalışma odasının pirinç kapı koluna takılı kalmış bir şey var... Koyu kırmızı, ince dokulu bir yün atkı ipliği."
            $ play_sfx_safe("clue_important.ogg", volume=0.85)
            devin "Bu evde bu renkte ve dokuda tek bir atkı gördüm: Eleanor Northcutt'ın omuzlarındaki kırmızı atkı."
            devin "Kapı koluna takıldığına göre Eleanor bu gece çalışma odasına aceleyle girip çıkmış. Bunu ona sormalıyım."
            $ add_clue("iplik")
        else:
            devin "Çalışma odasının kapı koluna takılmış kırmızı atkı ipliği. Eleanor'un bu gece odaya girdiğinin kanıtı."

    elif cid == "mektup":
        if "mektup" not in collected_clues:
            $ play_sfx_safe("paper_rustle.ogg", volume=0.9)
            devin "Çalışma masasının üzerindeki evrakların arasında, Aaron'ın el yazısıyla yazılmış yarım kalmış bir mektup buldum. Doğrudan Edward'a hitap ediyor:"
            $ play_sfx_safe("clue_important.ogg", volume=0.9)
            "{i}'Bu gece o kapının hesabını vereceksin. Her şeyi anlatacağım. Eğer susarsan, bütün emirleri kendi başına verdiğini söyleyeceğim.'{/i}"
            devin "Mürekkepli satırlar yarıda kalmış. Aaron 31 Aralık 1986 yılbaşı gecesi yaşanan fabrika yangınındaki kilitli doğu kapısının tüm suçunu bu gece Edward'ın üzerine yıkmaya hazırlanıyordu."
            devin "Bu, mirasla ilgili kişisel bir not değil — doğrudan bir tehdit. Katil için bundan daha keskin bir motivasyon olamaz."
            $ add_clue("mektup")
        else:
            devin "Çalışma masasında bulunan, Aaron'ın Edward'a hitaben yazdığı yarım mektup: 1986'daki kilitli kapının tüm suçunu Edward'a yıkacağını açıkça yazmış."

    elif cid == "gecit":
        if "gecit" not in collected_clues:
            $ play_sfx_safe("keys_jingle.ogg", volume=0.8)
            devin "Kütüphanenin kuzey duvarındaki dev maun kitaplığın dibinde ince sürtünme izleri var. Gizli bir mandal arkasından dar bir servis geçidi açılıyor..."
            $ play_sfx_safe("door_heavy.ogg", volume=0.85)
            $ play_sfx_safe("clue_important.ogg", volume=0.9)
            "Ahşap kapı tek bir gıcırtı bile çıkarmadan kaydı. Menteşeler {b}yeni yağlanmış{/b} — koridoru kullanmadan doğrudan Aaron'ın çalışma odasına çıkıyor."
            devin "Geçidin tozunda taze ayak izleri var; izlerden birinin {b}topuğunda belirgin bir eksik köşe{/b} dikkat çekiyor."
            devin "Köşede bırakılmış soğuk bir {b}tabanca{/b} da duruyor! Namlusu hâlâ barut kokuyor. Cinayet silahı burada!"
            $ add_clue("gecit")
        else:
            devin "Yeni yağlanmış gizli servis geçidi. Tozda topuğunda eksik köşe bulunan taze bir ayak izi ve köşede bırakılmış soğuk bir tabanca var."

    elif cid == "salter":
        if "salter" not in collected_clues:
            $ play_sfx_safe("light_switch.ogg", volume=0.9)
            devin "İç sera ile bağlantılı jeneratör bölümündeyim. Sigorta kutusunun kapağını fenerle dikkatlice kontrol ediyorum..."
            $ play_sfx_safe("clue_important.ogg", volume=0.9)
            devin "Hiçbir kısa devre, yanık izi ya da fırtınadan kaynaklı arıza yok. Jeneratör sigortası kendiliğinden atmamış — {b}elle çıkarılıp yeniden takılmış!{/b}"
            devin "Ayrıca hemen yan taraftaki iç seranın saksılarından taşmış nemli toprağa basılmış taze çamurlu ayak izleri seçiliyor; dışarıya değil, yeniden malikânenin içine dönüyorlar."
            $ add_clue("salter")
        else:
            devin "Jeneratörde arıza yok; sigorta elle çıkarılıp yeniden takılmış. Ayrıca iç seradaki saksı toprağından bulaşmış çamurlu izler seçiliyor."

    return


# ==============================================================================
# FİNAL YÜZLEŞMESİ VE 5 AYRI FİNAL
# ==============================================================================

label final_confrontation:
    $ stop_skipping()
    if not (isinstance(accused_suspect, str) and accused_suspect in SUSPECTS):
        $ accused_suspect = None
        $ final_phase = False
        jump exploration_loop

    $ final_phase = True

    scene bg_salon with dissolve
    $ play_bgm_safe("m3_noir_crime.ogg", fadein=1.0, fadeout=0.8, volume=0.65)
    $ play_ambience_safe("fireplace.ogg", fadein=1.0, fadeout=0.8, volume=0.3)

    "Gece yarısı yaklaşırken salondaki şöminenin ve yılbaşı ağacının etrafında beş şüpheli toplanmıştı. Dışarıdaki tipi camları döverken içeride kimse nefes bile almıyordu."
    "Masanın ortasında gecenin tüm kanıtları diziliydi: Victor'un 1986 vardiya defterinden aldığı sayfa, Aaron'ın iki ayrı mektubu, 22.40'ta durmuş kırık cep saati ve gizli geçitte bulunan tabanca."

    devin "Soruşturma bitti. Bu evin duvarları 31 Aralık 1986 yılbaşı gecesinden beri aynı yalanı saklıyor — ama bu gece o yalanı korumak için biri tetiği çekti."
    devin "Aaron Northcutt'ı kimin öldürdüğünü biliyorum."

    if accused_suspect == "edward":
        # ------------------------------------------------------------------
        # BÖLÜM 8 & 9 — DOĞRU FİNAL: THE LAST CONFESSION + SON SÖZ
        # ------------------------------------------------------------------
        devin "Katil sensin, Edward."

        edward "Dedektif, ağır bir hata yapıyorsunuz. Saat 22.38 ile 22.43 arasında elektrik kesildiğinde jeneratör odasındaydım; evin ışıklarını geri getiren benim."
        devin "Jeneratör sigortası fırtınadan atmadı, Edward. Onu {b}elle çıkarıp yeniden taktın{/b}. Çünkü karanlığa ihtiyacın vardı."
        devin "Sonra ana koridora hiç çıkmadan içeri sızdın. {b}Gizli bir geçit bulduk.{/b}"

        edward "Saçmalık! Kütüphanedeki geçit yıllardır kullanılmaz."

        $ play_sfx_safe("suspense_sting.ogg", volume=0.95)

        devin "{b}Ben geçidin nerede olduğunu söylemedim.{/b}"

        "Salona buz gibi bir sessizlik çöktü. Eleanor elini ağzına kapattı; Victor bir adım öne çıktı; Margaret'in bakışları yavaşça Edward'a kilitlendi."

        devin "Menteşeleri yeni yağlamıştın. Geçidin tozundaki taze ayak izinin topuğunda eksik bir köşe var — tıpkı senin yıpranmış ayakkabı topuğun gibi."
        devin "Saat 22.40 civarında Margaret kütüphane tarafından kemerindeki o büyük gümüş halkaya bağlı küçük anahtarların sesini duydu."
        devin "Ve masadaki bu yarım mektup... Aaron sana açıkça yazmış: 31 Aralık 1986 yılbaşı gecesi fabrika yangınında doğu kapısını kilitleme emrini kendi başına verdiğini söyleyecekti. On iki yıl sustun — ama bu gece seni harcayacağını görünce geçitten girdin ve onu vurdun."

        # DRAMATİK SES KURALI: İtiraftan hemen önce mutlak sessizlik
        window hide
        $ stop_bgm_safe(fadeout=0.3)
        $ stop_ambience_safe(fadeout=0.3)
        pause 1.5
        $ play_sfx_safe("heartbeat_suspense.ogg", volume=0.95)

        edward "Evet. Aaron'ı saat 22.40 civarında ben vurdum. Tabancayı geçitte bıraktım..."
        edward "1986 yılbaşı gecesi doğu kapısını kilitlememi bana Aaron emretti. 'Makineler kurtulmadan kimse çıkmasın' dedi. On yedi yaşındaki o çocuğun kapıya vuruşunu on iki yıldır her gece duyuyorum."
        edward "Bana 'susarsan seni korurum' dedi. On iki yıl gölgesi oldum. Ama bu akşam tüm suçu tek başına üstüme yıkacağını söylediğinde... dayanamadım."
        edward "Ben canavar değilim..."
        devin "Ama bir canavarın emrini yerine getirmek seni masum yapmaz."

        # DOĞRU FİNAL: THE LAST CONFESSION
        scene bg_final_dogru with dissolve
        $ play_bgm_safe("m5_hope_despair.ogg", fadein=1.5, fadeout=1.0, volume=0.7)
        $ play_sfx_safe("clock_twelve.ogg", volume=0.9)

        "Malikânenin büyük duvar saati ağır ağır on ikiyi vurdu. 1 Ocak 1999 — 00.00. Destek ekibinin siren ışıkları tepenin ucundan görünürken, on iki yıllık karanlık nihayet aralanıyordu."

        "Edward direnmeden gözaltına alındı; kemerindeki gümüş halkalı anahtarlar girişteki masanın üzerinde soğukça parlayıp kaldı."

        victor "1986 vardiya defterinin bu sayfası artık polis kayıtlarına geçecek. Ağabeyim Daniel'in adı sonunda temize çıkacak."

        samuel "Destek ekibi içeri girdiğinde 1986'daki sahte rapor için ben de itirafta bulunacağım. Bu vicdan yükünü artık saklamayacağım."

        eleanor "Amcamın mirasını da bu evin yalanlarını da istemiyorum. Her şeyden vazgeçiyorum."

        "Margaret buz tutmuş pencerenin önünde, avucunda oğlu Thomas'ın solmuş fotoğrafıyla duruyordu."
        margaret "Ben yalnızca Thomas'ın adının bir yalanın içinde kaybolmamasını istedim. Gerçeği artık herkes bilsin."

        "{b}DOĞRU FİNAL — THE LAST CONFESSION{/b}\n\n{color=#F0C97A}CASE SOLVED — THE TRUTH NEVER DIES.{/color}"

        # SON SÖZ (Yalnızca Doğru Final'den sonra — Güncel PDF Revizyonu)
        "{b}SON SÖZ{/b}\n\nBu evde herkes geçmişinin bir parçasıyla yüzleşti. Eleanor kendi çıkarını, Victor ağabeyinin adını, Samuel kariyerini, Margaret oğlunun hatırasını korumaya çalıştı. Edward ise kendi sorumluluğundan kaçtı."
        "On iki yıl önce bir yılbaşı gecesi başlayan yalan, 1999'un ilk dakikalarında açığa çıktı. Yeni bir yıl, geçmişi silmek değil, onunla yüzleşmek demektir."

    elif accused_suspect == "victor":
        # ------------------------------------------------------------------
        # BÖLÜM 10 — YANLIŞ FİNAL 1: THE WRONG MAN (VICTOR)
        # ------------------------------------------------------------------
        devin "Katil sensin, Victor. Ağabeyin Daniel'in intikamını almak için karanlıktan yararlandın."

        victor "Yine mi?! On iki yıl önce ağabeyimi yaktınız, şimdi de suçu bana mı yıkıyorsunuz? Ben saat 22.05'te odaya sadece 1986 vardiya defterinin sayfasını almak için girdim — Aaron'ı öldürmedim!"

        edward "Dedektif, doğru kararı verdiğinize inanıyorum."

        scene bg_final_yanlis with dissolve
        $ play_bgm_safe("m4_haunted_past.ogg", fadein=1.5, fadeout=1.0, volume=0.7)
        $ play_sfx_safe("fire_crackling.ogg", volume=0.85)

        "Gece yarısını geçtikten saatler sonra, malikâne derin bir sessizliğe gömüldü."
        "Edward kütüphanedeki kilitli belge bölmesini açtı. 1986 fabrika kayıtlarını ve sararmış eski bir fotoğrafı alıp şöminenin önüne yürüdü."

        $ play_sfx_safe("paper_rustle.ogg", volume=0.85)

        "Kâğıtlar alevlere dokunur dokunmaz kıvrılıp küle dönüştü. Ateşin kızıl ışığı Edward'ın duygusuz yüzünde titreşti."

        edward "On iki yıl boyunca sustum... Bu gece de kimse gerçeği duymadı."
        edward "Mutlu yıllar..."

        "{b}YANLIŞ FİNAL — THE WRONG MAN{/b}\n\n{color=#E07A8C}CASE FAILED — SOME LIES SURVIVE FOREVER.{/color}"

    elif accused_suspect == "eleanor":
        # ------------------------------------------------------------------
        # BÖLÜM 11 — YANLIŞ FİNAL 2: THE HEIRESS (ELEANOR)
        # ------------------------------------------------------------------
        devin "Katil sensin, Eleanor. Mirası kaybetme korkusu seni amcanı susturmaya itti."

        eleanor "Mektubu aldım, evet. Ondan nefret ediyordum. Ama onu ben öldürmedim!"

        "Eleanor ağlayarak salondan götürülürken, kimse kapının yanındaki uşağın soğuk bakışlarını fark etmedi."

        scene bg_final_yanlis with dissolve
        $ play_bgm_safe("m4_haunted_past.ogg", fadein=1.5, fadeout=1.0, volume=0.7)

        edward "Bazen insan, gerçeği görmemek için yalnızca görmek istediğine bakar."

        $ play_sfx_safe("paper_rustle.ogg", volume=0.85)

        "Gece ilerlediğinde Edward kütüphanedeki kilitli belge bölmesini açtı. Aaron'ın 1986 yangınına dair gerçek emirlerini çıkarıp tek tek yok etti."

        "{b}YANLIŞ FİNAL — THE HEIRESS{/b}\n\n{color=#E07A8C}CASE FAILED — THE WRONG HEIRESS.{/color}"

    elif accused_suspect == "samuel":
        # ------------------------------------------------------------------
        # BÖLÜM 12 — YANLIŞ FİNAL 3: THE FALSE WITNESS (DR. SAMUEL)
        # ------------------------------------------------------------------
        devin "Katil sensin, Dr. Samuel. 1986'daki sahte raporun ortaya çıkmasını engellemek için Aaron'ı öldürdün."

        samuel "Yıllar önce yaptığım hatanın cezasını çekmeliyim. Ama bu cinayeti ben işlemedim."

        "Dr. Samuel başı öne eğik hâlde salondan çıkarıldı. Ardında derin, ağır bir sessizlik kaldı."

        scene bg_final_yanlis with dissolve
        $ play_bgm_safe("m4_haunted_past.ogg", fadein=1.5, fadeout=1.0, volume=0.7)
        $ play_sfx_safe("fire_crackling.ogg", volume=0.85)

        edward "Doktorun geçmişte yalan söylemiş olması, bu gece de yalan söylediği anlamına gelmez."

        $ play_sfx_safe("paper_rustle.ogg", volume=0.85)

        "Malikâne boşaldığında Edward, kütüphanedeki gizli bölmeden çıkardığı 1986 kayıtlarını şöminenin kor ateşine bıraktı. Küller bacadan kar fırtınasına karıştı."

        "{b}YANLIŞ FİNAL — THE FALSE WITNESS{/b}\n\n{color=#E07A8C}CASE FAILED — THE WRONG WITNESS.{/color}"

    elif accused_suspect == "margaret":
        # ------------------------------------------------------------------
        # BÖLÜM 13 — YANLIŞ FİNAL 4: THE SILENT WITNESS (MARGARET)
        # ------------------------------------------------------------------
        devin "Katil sensin, Margaret. Oğlun Thomas'ın intikamını almak için on iki yıl bu evde bekledin."

        margaret "Ben yalnızca oğlumun başına ne geldiğini öğrenmek istedim. Beni dinlemediniz bile."

        "Margaret salondan götürülürken, oğlu Thomas'ın solmuş siyah-beyaz fotoğrafı masanın üzerinde sahipsiz kaldı."

        scene bg_final_yanlis with dissolve
        $ play_bgm_safe("m4_haunted_past.ogg", fadein=1.5, fadeout=1.0, volume=0.7)

        edward "Hepimiz bir şey kaybettik. Ama adalet, yalnızca kimin daha çok acı çektiğine bakmaz."

        $ play_sfx_safe("keys_jingle.ogg", volume=0.85)

        "Gece derinleştiğinde Edward kütüphanedeki belge bölmesinin kapağını kapattı ve kemerindeki gümüş halkalı anahtarıyla kilidi yavaşça çevirdi. Gerçek bir kez daha karanlığa gömüldü."

        "{b}YANLIŞ FİNAL — THE SILENT WITNESS{/b}\n\n{color=#E07A8C}CASE FAILED — THE SILENT WITNESS.{/color}"

    else:
        $ accused_suspect = None
        $ final_phase = False
        jump exploration_loop

    window hide
    pause 2.0

    menu:
        "Gece sona erdi. Ne yapmak istersin?"

        "Tekrar Oyna":
            $ play_sfx_safe("ui_click.ogg", volume=0.8)
            jump start

        "Ana Menüye Dön":
            $ play_sfx_safe("ui_click.ogg", volume=0.8)
            $ stop_bgm_safe(fadeout=0.8)
            $ stop_ambience_safe(fadeout=0.8)
            return
