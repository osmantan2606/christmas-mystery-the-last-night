# ==============================================================================
# Christmas Mystery: The Last Midnight
# Şüpheli Sorgu Sahneleri (5 Şüpheli — SideImage Sol Portreli Revizyon)
# ==============================================================================


# ------------------------------------------------------------------------------
# 1. EDWARD (MALİKÂNE UŞAĞI, 48)
# ------------------------------------------------------------------------------
label interrogate_edward:
    $ stop_skipping()
    $ play_bgm_safe("m3_noir_crime.ogg", fadein=0.8, fadeout=0.8, volume=0.45)

    if "edward" not in questioned_suspects:
        edward "Bana sormak istediğiniz bir şey mi var, Dedektif? Bu eve on iki yıldır hizmet ediyorum; elimden geldiğince yardımcı olacağım."
        devin "Saat 22.38 ile 22.43 arasında elektrik kesildiğinde tam olarak neredeydiniz, Edward?"
        edward "Jeneratör odasındaydım. Fırtına başladığından beri ışıklar titriyordu, kontrol etmek için inmiştim. Sigorta attı sandım; 22.43'te yeniden devreye alıp içeri döndüm."
    else:
        edward "Tekrar mı konuşuyoruz, Dedektif? Jeneratör odası konusunda ifadem değişmedi."

    menu:
        "Edward'a nasıl yaklaşacaksın?"

        "Şüpheci sor: 'Elektrik kesildiği saniye jeneratör odasında olman fazla tesadüf.'":
            devin "Tam elektrik kesintisi sırasında, tam da karanlığı yaratan yerde olman bana pek tesadüf gibi gelmiyor, Edward."
            edward "Büyük bir malikâneyi fırtına ortasında ayakta tutmak tesadüf değil, görev bilincidir, Dedektif. O beş dakika boyunca jeneratörün başındaydım; çalışma odasına o kadar kısa sürede ulaşamazdım."

        "Sakin sor: 'Jeneratörün arıza kaydı yok, neden sigorta atsın?'":
            devin "Evin tesisatına baktım. Jeneratörün yakın zamanda tek bir arıza kaydı bile yok. Neden tam 22.38'de sigorta atsın?"
            edward "(Kısa bir duraksamanın ardından sesini toparlar; kemerindeki büyük gümüş halkada asılı küçük anahtarlar hafifçe şıngırdar.) Kış aylarında nem ve rüzgâr eski sigortayı düşürebilir. Kayıt tutulacak bir arıza değildi."
            devin "(Cevabı fazla pürüzsüz... Sanki bunu sormamı önceden bekliyordu.)"

        "Agresif bastır: 'Aaron'la bu akşam ne konuştunuz, gerçeği saklama!'":
            devin "Aaron Northcutt bu gece 31 Aralık 1986 yılbaşı gecesiyle ilgili önemli bir yüzleşmeye hazırlanıyordu. Akşam sana ne söyledi, Edward?"
            edward "Bay Northcutt'ın özel işlerine karışmak haddim değildir. Bana yalnızca yılbaşı servisi için talimat verdi, hepsi bu."
            devin "(Yüz ifadesi taş gibi. Ama çene kasları gerildi.)"

        "[[Kanıt Göster] Bulduğun kanıtlarla yüzleştir" if ("salter" in collected_clues or "gecit" in collected_clues or "mektup" in collected_clues):
            $ play_sfx_safe("suspense_sting.ogg", volume=0.85)
            $ edward_confronted = True
            if "salter" in collected_clues:
                devin "Jeneratör odasını inceledim, Edward. Hiçbir arıza yok — sigorta fırtınadan atmamış, {b}elle çıkarılıp yeniden takılmış{/b}."
            if "gecit" in collected_clues:
                devin "Üstelik yeni yağlanmış gizli bir servis geçidi buldum. Tozda topuğunda eksik köşe bulunan taze bir ayak izi — ve geçitte bırakılmış bir tabanca var."
            if "mektup" in collected_clues:
                devin "Ve Aaron'ın doğrudan sana yazdığı yarım mektup var: 'Bu gece o kapının hesabını vereceksin... Eğer susarsan bütün emirleri kendi başına verdiğini söyleyeceğim.'"
            edward "(Soğukkanlı maskesi bir anlığına çatlar; ellerini arkasında sımsıkı yumruk yapar, eklemleri bembeyaz olur.)"
            edward "Eski bir evin tozlu sırlarını bana yamamaya çalışıyorsunuz, Dedektif. Somut bir suçlamanız varsa herkesin önünde söyleyin — yoksa işimin başına döneyim."
            devin "(İlk kez soğukkanlılığı sarsıldı. Ellerini saklamaya çalışıyor...)"

    $ mark_questioned("edward")
    return


# ------------------------------------------------------------------------------
# 2. ELEANOR NORTHCUTT (AİLENİN MİRASÇISI / YEĞEN, 26)
# ------------------------------------------------------------------------------
label interrogate_eleanor:
    $ stop_skipping()
    $ play_bgm_safe("m3_noir_crime.ogg", fadein=0.8, fadeout=0.8, volume=0.45)

    if "eleanor" not in questioned_suspects:
        eleanor "Bana suçluymuşum gibi bakmayın, Dedektif. Amcamla anlaşamadığımız doğru, ama 22.38'de elektrik kesildiğinde üst kat koridorundaydım."
        devin "Yine de bu akşam Aaron'la sert bir tartışma yaşadığınız söyleniyor, Eleanor."
    else:
        eleanor "Hâlâ benden mi şüpheleniyorsunuz? Söyleyeceklerimi söyledim."

    menu:
        "Eleanor'a nasıl yaklaşacaksın?"

        "Empati kur: 'Amcan bu gece seni çok mu köşeye sıkıştırdı?'":
            devin "Aaron'ın kolay bir adam olmadığını biliyorum. Bu akşam aranızda tam olarak ne geçti?"
            eleanor "(Derin bir nefes alıp koyu kırmızı atkısına daha sıkı sarılır.) Her zaman her şeyi kontrol etmek isterdi. Bu gece vasiyetini değiştireceğini, beni mirastan çıkaracağını söyledi."
            eleanor "Bu ailenin tek mirasçısı benim, bütün geleceğimi bu isme bağladım! Ama onu öldürmedim, Dedektif. Sadece korktum..."

        "[[Kanıt Göster] Kırmızı iplik — çalışma odası kapı kolunda bulundu" if "iplik" in collected_clues:
            $ play_sfx_safe("clue_important.ogg", volume=0.85)
            $ eleanor_confronted = True
            devin "Çalışma odasının kapı koluna takılı kalmış bu kırmızı atkı ipliğini buldum, Eleanor. Senin atkından kopmuş."
            eleanor "(Gözleri irileşir, elini refleksle atkısının yıpranmış kenarına götürür.)"
            eleanor "Tamam... Yalan söyledim! Saat {b}22.12{/b} civarında çalışma odasına girdim. Amcamın benim için yazdığı kişisel {b}miras mektubunu{/b} masadan aldım."
            eleanor "Onu yok etmek istedim ama hâlâ bende. Buyurun, Dedektif. Yemin ederim bu yalnızca mirasla ilgili — çalışma odasındaki diğer yarım mektupla hiçbir ilgisi yok ve çıktığımda amcam hayattaydı!"

        "Baskı kur: 'Serveti kaybetmemek için çalışma odasına girdin, itiraf et!'":
            devin "Miras elinden gidiyordu, Eleanor. Saat 22.12 civarında çalışma odasına girdiğini biliyorum — oradan ne aldın?"
            eleanor "Pekâlâ! Bana yazılmış miras mektubunu aldım! Onu yok etmek istedim ama hâlâ bende, buyurun. Başka hiçbir şeye dokunmadım — amcama elimi bile sürmedim!"

    $ mark_questioned("eleanor")
    return


# ------------------------------------------------------------------------------
# 3. VICTOR (DANIEL'İN KÜÇÜK KARDEŞİ, 42)
# ------------------------------------------------------------------------------
label interrogate_victor:
    $ stop_skipping()
    $ play_bgm_safe("m3_noir_crime.ogg", fadein=0.8, fadeout=0.8, volume=0.45)

    if "victor" not in questioned_suspects:
        victor "Bu eve kendi isteğimle gelmedim, Dedektif. Aaron beni yılbaşı gecesi 'eski bir hesabı kapatmak için' çağırdı."
        devin "31 Aralık 1986 yangınında suçlanan Daniel senin ağabeyindi, değil mi Victor? Bu gece çalışma odasına girdin mi?"
    else:
        victor "Sana söyleyebileceğim başka bir şey yok, Dedektif. Ağabeyim gibi beni de günah keçisi mi yapacaksın?"

    menu:
        "Victor'a nasıl yaklaşacaksın?"

        "[[Kanıt Göster] Ayakkabılarındaki çamur iç seradan geliyor" if "salter" in collected_clues:
            $ play_sfx_safe("suspense_sting.ogg", volume=0.85)
            $ victor_confronted = True
            devin "Ayakkabılarındaki o nemli toprak iç seradaki saksıların toprağı, Victor. Jeneratör bölümünün hemen yanına neden gittin?"
            victor "(Çenesini sıkar, sonra pes ederek nefesini bırakır.) Tamam... Bu fırtınada dışarı çıkmadım; yalnızca biraz nefes almak için iç seraya geçtim, saksıların dibindeki nemli toprağa basmışım."
            victor "Saat {b}22.05{/b} civarında Aaron belge göstermek için beni çalışma odasına aldı ama 1986 vardiya defterini vermeyi reddetti. Dikkati dağıldığında defterden tek bir sayfa kopardım: doğu kapısını kilitleme emri Aaron'a ait... altındaki imza ise {b}Edward'ın{/b}!"
            victor "Sayfayı aldım ve çıktım. Saat 22.05'te Aaron sapasağlamdı. Ben karanlıkta pusu kurmam; ağabeyimin adını temize çıkarmak istedim."

        "Empati kur: 'Daniel'in suçsuz olduğuna inanıyorsun. Bu gece aradığını buldun mu?'":
            devin "Ağabeyin Daniel on iki yıl önce haksız yere suçlandı. Bu gece buraya gelmenin asıl sebebi o kanıttı, değil mi?"
            victor "(Gözlerindeki sertlik yerini derin bir yorgunluğa bırakır.) Saat 22.05'te Aaron bana belge göstermek için beni çalışma odasına aldı. O sırada 1986 vardiya defterinden o tek sayfayı aldım: kapıyı kilitleme emri Aaron'dan, altındaki imza ise Edward'dan."
            victor "Onu öldürmeme gerek yoktu, Dedektif. Elimdeki o sayfa zaten gerçeği ortaya çıkarmaya yeterdi."

        "Tehdit et: 'İntikam için en güçlü sebep sende! Gerçeği söylemezsen seni tutuklarım.'":
            devin "Aaron aileni mahvetti, Victor. Bu evdeki en güçlü intikam sebebi sende. Çalışma odasında ne yaptığını hemen söyle!"
            victor "Tehditlerin beni korkutmuyor. Saat 22.05'te Aaron beni belge göstermek için odaya aldı; ben de 1986 vardiya defterinin o sayfasını aldım — Aaron'ın emri ve Edward'ın imzası orada duruyor. Çıktığımda Aaron yaşıyordu, fırtınada dışarı da çıkmadım."

    $ mark_questioned("victor")
    return


# ------------------------------------------------------------------------------
# 4. DR. SAMUEL (AİLE DOKTORU, 51)
# ------------------------------------------------------------------------------
label interrogate_samuel:
    $ stop_skipping()
    $ play_bgm_safe("m3_noir_crime.ogg", fadein=0.8, fadeout=0.8, volume=0.45)

    if "samuel" not in questioned_suspects:
        samuel "Ah, Dedektif... Bu korkunç bir gece. Bay Northcutt beni saat {b}22.20{/b}'de kalp ilaçları için çalışma odasına çağırdı; onu canlı gören son kişi bendim."
        samuel "Saat {b}22.48{/b}'de Margaret beni çağırdığında ise artık çok geçti — ölümünü orada doğruladım."
    else:
        samuel "Başka bir tıbbi detay mı gerekiyor, Dedektif? Bildiğim her şeyi paylaşmaya hazırım."

    menu:
        "Dr. Samuel'e nasıl yaklaşacaksın?"

        "Profesyonel sor: 'Tıbbi bulgulara göre ölüm tam olarak hangi aralıkta gerçekleşti?'":
            devin "Doktor, kişisel duyguları bir kenara bırakalım. Vurulma ve bedenin durumuna göre Aaron ne zaman öldü?"
            samuel "(Gözlüğünü düzeltip mesleki bir ciddiyete bürünür.) Saat 22.20'de canlıydı, 22.48'de ölü olduğunu doğruladım. Kırık cep saatindeki {b}22.40{/b} tek başına kesin tıbbi ölüm saati sayılmaz, ama çok güçlü bir ipucu."
            samuel "Bedenin durumu 22.38–22.43 elektrik kesintisi aralığıyla tamamen örtüşüyor. Fırtına o kadar şiddetliydi ki silah sesi rüzgârın içinde kaybolmuş olmalı."

        "Suçlayıcı sor: '1986 fabrika yangınındaki raporu sen imzaladın, değil mi?'":
            devin "31 Aralık 1986 yangınındaki o kaza raporunda senin imzan var, Doktor. Aaron gerçeği açıklasaydı kariyerin de özgürlüğün de biterdi."
            samuel "(Yüzü kireç gibi solar.) Evet... Aaron o gece beni tehdit etti. 'Kilitli kapıdan tek satır yazmayacaksın, basit ihmal diyeceksin' dedi. Korktum ve imzaladım."
            samuel "Ama Aaron'ı öldürmek beni kurtarmaz, tam tersine polisi bu eve çekerdi! Benim korkaklığım on iki yıl önceydi, bu gece değil."

        "Psikolojik bastır: 'Bazen bir imza, bir silahtan fazla hayat mahveder, Doktor.'":
            devin "Bazen tek bir imza, bir silahtan çok daha fazla hayatı mahveder, Samuel. Thomas'ın ölümünü ve Daniel'in suçlanmasını o gece mühürledin."
            samuel "(Ellerinin titremesini gizleyemez, gözlüğünü çıkarıp yüzünü ovuşturur.) Bunu her sabah aynada kendime söylüyorum zaten..."
            samuel "Ama 22.20'de bana baktığında hedefinde ben yoktum, Dedektif. 'Bu gece o kapıyı kilitleyen kişi hesabını verecek' dedi. Sözünü ettiği kişi bu evin içindeydi."

    $ mark_questioned("samuel")
    return


# ------------------------------------------------------------------------------
# 5. MARGARET (MALİKÂNE HİZMETÇİSİ, 59)
# ------------------------------------------------------------------------------
label interrogate_margaret:
    $ stop_skipping()
    $ play_bgm_safe("m3_noir_crime.ogg", fadein=0.8, fadeout=0.8, volume=0.45)

    if "margaret" not in questioned_suspects:
        margaret "On iki yıldır bu evin her köşesini temizlerim, Dedektif. Duvarların arkasındaki her sesi tanırım."
        $ play_sfx_safe("keys_jingle.ogg", volume=0.85)
        margaret "Saat {b}22.38{/b}'de ışıklar kesildiğinde koridora en yakın kişi bendim. {b}22.40{/b} civarında kütüphane tarafından {b}Edward'ın kemerindeki büyük gümüş halkaya bağlı küçük anahtarların sesini{/b} duydum — on iki yıldır bu sesi duyuyorum. Karanlıkta yüzünü görmediğim için kesin teşhis saymam ama o sesi asla karıştırmam."
        devin "31 Aralık 1986 yangınında oğlunuz Thomas'ı kaybettiğinizi öğrendim, Margaret. Neden hâlâ Northcutt Malikânesi'nde kalıyorsunuz?"
    else:
        $ play_sfx_safe("keys_jingle.ogg", volume=0.85)
        margaret "Bana tekrar sormak istediğiniz bir şey mi var, Dedektif? Saat 22.40 civarında kütüphane tarafından duyduğum Edward'ın kemerindeki büyük gümüş halkaya bağlı küçük anahtarların sesi hâlâ kulaklarımda."

    menu:
        "Margaret'e nasıl yaklaşacaksın?"

        "Empati kur: 'Oğlun Thomas için mi on iki yıldır bu evde bekliyorsun?'":
            devin "Acınızı tahmin bile edemem, Margaret. Oğlunuzun ölümünden sorumlu olan adamın çatısı altında neden on iki yıl geçirdiniz?"
            margaret "(Ellerini önlüğünün üzerinde birleştirir, sesi kırık ama sakindir.) Thomas on yedi yaşındaydı. 1986 yılbaşından hemen önce bana bir söz vermişti: 'Anne, bir gün büyük, sıcak bir evde hiç üşümeden yeni yıla gireceğiz.'"
            margaret "O doğu kapısını kimin kilitlediğini öğrenmeden bu evden çıkamazdım. Bu evde kalmamın tek sebebi oğlumun adının bir yalanın içinde kaybolmamasıydı."
            $ play_sfx_safe("keys_jingle.ogg", volume=0.9)
            margaret "Ve bu gece saat {b}22.40{/b} civarında kütüphane tarafından {b}Edward'ın kemerindeki büyük gümüş halkaya bağlı küçük anahtarların sesini{/b} duydum, Dedektif. On iki yıldır bu sesi duyuyorum — yüzünü görmesem de o an jeneratör odasında değildi."

        "Şüpheyle sor: 'Elektrik kesintisinde kütüphane tarafından tam olarak ne duydun?'":
            devin "Saat 22.38'de ışıklar kesildiğinde koridora en yakın kişi sizdiniz, Margaret. Karanlıkta ne duydunuz?"
            $ play_sfx_safe("keys_jingle.ogg", volume=0.9)
            margaret "Saat {b}22.38{/b}'de ışıklar gitti. Hemen ardından, {b}22.40{/b} civarında kütüphane duvarının arkasından hafif bir ses ve tanıdık bir metal şıngırtısı duydum — {b}Edward'ın kemerindeki büyük gümüş halkaya bağlı küçük anahtarların sesiydi{/b}. On iki yıldır bu sesi duyuyorum."
            margaret "Saat {b}22.43{/b}'te ışıklar geri geldi, {b}22.46{/b}'da çalışma odasına girdiğimde Bay Northcutt'ı cansız buldum. Karanlıkta kimsenin yüzünü görmediğim için bunu kesin bir teşhis saymam, Dedektif... ama o anahtar sesini asla karıştırmam."

        "Baskı kur: 'On iki yıllık öfke bu gece taşmış olamaz mı, Margaret?'":
            devin "Oğlunuzu elinizden alan adam her gün gözünüzün önündeydi. Karanlıkta Aaron'ı durduran siz olamaz mısınız?"
            margaret "(Gözlerini kaçırmadan doğrudan Devin'e bakar.) Öfkem vardı, Dedektif; bunu inkâr etmem. Ama benim elim kanlı değil."
            $ play_sfx_safe("keys_jingle.ogg", volume=0.9)
            margaret "22.38'de elektrik kesildi, {b}22.40{/b} civarında kütüphane yönünden {b}Edward'ın kemerindeki büyük gümüş halkaya bağlı küçük anahtarların sesini{/b} duydum; 22.43'te ışıklar döndü ve 22.46'da cesedi buldum. On iki yıldır bu sesi duyuyorum — yüzünü görmedim diye kesin teşhis diyemem ama o sesin peşinden gidin."

    $ mark_questioned("margaret")
    return
