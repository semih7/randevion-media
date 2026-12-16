# RandeviON Instagram — içerik ve paylaşım kılavuzu

Bu depo @randevion Instagram hesabının günlük story ve Reels üretim hattıdır. Kullanıcı (sahibi) Türkçe konuşur; ona Türkçe yaz.
Dosyalar GitHub Pages ile şu adresten yayınlanır: `https://semih7.github.io/randevion-media/<yol>` (push'tan sonra ~1 dk).

## Ürün
RandeviON: Türkiye'de randevuyla çalışan işletmeler için web tabanlı online randevu sistemi (randevion.com.tr). Henüz lansman öncesi.
- İşletmeye özel randevu linki (Instagram, Google, WhatsApp'ta paylaşılır); müşteri uygulama indirmeden, hesap açmadan 30 saniyede hizmet + saat seçer.
- Anında konumlu onay maili (yol tarifi linkiyle), randevudan önce otomatik mail + WhatsApp hatırlatma.
- Akıllı takvim (hizmet süresi, mola, tatil, çakışma önleme), personel ve şube bazlı takvim, müşteri kartı + notlar, yoğun saat raporları, telefonla gelen randevuyu panelden elle ekleme.
- Ödeme/kapora özelliği yok (ödeme işletmede kalır). Paket fiyatı yayınlanmadı.
- Sloganlar: "Müşterileriniz 30 saniyede randevu alsın." · "Takviminiz kendini doldursun." · "Telefon trafiğine son."
- Hedef kitle: randevuyla çalışan küçük işletme sahipleri — kuaför, berber, güzellik salonu, diş kliniği, diyetisyen, psikolog, pilates/yoga stüdyosu, spa, veteriner. Telefon trafiğinden ve gelmeyen müşteriden yorulmuş, genelde tek başına ya da küçük ekiple çalışan kişiler. Ton: samimi, kısa, net, "siz" hitabı.

## Kesin kurallar (kullanıcının talimatı)
1. "Erken erişim", "listeye katıl", "erken erişim al" gibi ifadeler HİÇBİR içerikte yer almaz. Çağrı her zaman: **"Bilgi ve iletişim için DM üzerinden mesaj atabilirsiniz."** / "DM'den yazın 💬".
2. Mobil uygulama ya da uygulama bildirimi gösterilmez (ürün web tabanlı). Telefon çerçevesi içinde "uygulama" görünümü yok; arayüz parçaları kart olarak çizilir.
3. Logo: yalnızca `brand/logo-mark.png` (resmi logo, şeffaf). Arkasına beyaz kart/zemin konmaz; açık zeminlerde kullan. Koyu zeminde zorunluysa örnekteki gibi küçük açık lavanta yuvarlak kare içinde.
4. Rakamlar sektörel tahmin olabilir ama makul olmalı (ör. gelmeme oranı %5–15, günde 8–20 randevu). %988 gibi anlamsız rakam yok. Tahmini hesaplara "Örnek hesap" notu düş. Sahte müşteri yorumu / sahte işletme referansı yok; örnek isimler (Atölye Saç Tasarım, Elif Hanım) açıkça örnek arayüzde kalabilir.
5. Hiçbir şey kullanıcının o sohbetteki açık onayı olmadan paylaşılmaz.

## Tasarım sistemi
- `templates/base.css` (Outfit fontu, renkler): lacivert `#0A0F3D`, mor→mavi geçiş `#C04BF2 → #2563FF`, zemin lavanta `#F7F6FF`.
- Örnekler (kullanıcı onayladı, stil referansı): `templates/examples/s1..s4.html` + `.jpg`, `templates/examples/reel.html`.
- Post: 1080×1350 JPEG (4:5), `python3 tools/render.py post content/D/p1.html content/D/p1 N` → p1_1..N.jpg; karuselde HTML `window.slide(n)` tanımlar (sınıf adı olarak `.on` kullanma, base.css'te gradyan yazı). Altta logo + wordmark ve sayfa numarası. (Story artık kullanılmıyor.)
- Reels ortak yardımcıları: `templates/reel-core.js` (scene, inn, pop, count). Örnek Reels'lar: `content/2026-12-10/reel1..4.html`, `content/2026-12-11/reel5.html`.
- Reels: 1080×1920 MP4, 30 fps, 14–20 sn, `window.render(t)` ile deterministik animasyon, sahneler arası örtüşen geçiş. Reels sessiz olmaz: videoya kilitli özgün müzik eklenir (tools/score.py; kullanıcı 11 Aralık'ta müziği seçti). Son sahne logo + DM çağrısı.
- Her gün yeni HTML yaz; örneklerin yapısını ve sınıflarını kopyala, içeriği değiştir. Aynı başlık/kurgu tekrar etmesin.

## Günlük şablon (14 Aralık 2026'dan itibaren: günde 2 Reels + 1 post, story YOK)
Amaç: Reels'larla hedef kitleye (randevulu çalışan işletme sahipleri) ulaşıp DM'den müşteri kazanmak. Saatler ilk ölçümlerde en çok erişim/etkileşim alan saatlerden seçildi (10–12 Aralık: 12:00 ve 21:30 en yüksek erişim ve izlenme); veriye göre gözden geçir, değiştirmeden önce kullanıcıya sor.

| Saat (İstanbul) | Tür | Not |
|---|---|---|
| 12:00 | Reels 1 | Öğle arası: klinik/danışmanlık (diş, diyetisyen, psikolog, veteriner) ya da hesap/ipucu/liste |
| 19:00 | Post | Feed post (1080×1350 JPEG): tek görsel ya da 2–10 kartlık karusel (ipucu, liste, örnek arayüz, SSS). Kaydedilmeye ve DM'e yönelik. |
| 21:30 | Reels 2 | Akşam: güzellik / kuaför / berber / spa / stüdyo ya da duygusal "gün bitmiyor" / önce-sonra |

Reels format havuzu (aynı gün aynı format iki kez olmasın): Problem→Çözüm · Müşterinin gözünden (linkten onay mailine) · Önce/Sonra · Maliyet hesabı (örnek hesap) · Sektöre seslenen liste ("Berberler: bu 3 şeyi yaşıyorsunuz") · Özellik yakın plan · SSS ("Müşterim uygulama indirmek zorunda mı?") · Mit/gerçek · "X saniyede kurulum/randevu" sayacı · Marka/slogan.
Sektör rotasyonu: kuaför, berber, güzellik salonu, diş kliniği, diyetisyen, psikolog, pilates/yoga, spa, veteriner. Bir günde en az 3 farklı sektöre seslen; bir sektöre ait Reels'larda o sektörün dili ve örnekleri olsun (fade, dolgu, seans, kontrol muayenesi…).

## Hedef kitleye ulaşma ve kaybetmeme kuralları
- İlk 1 saniyede kime seslendiğini söyle: üstte sektör etiketi (chip) + büyük kanca cümlesi ("Berberler 👇", "Diş klinikleri bunu bilmeli"). Sessiz izlenir: tüm anlam ekrandaki yazıda.
- 14–18 sn; her sahnede tek fikir; yazılar büyük; son sahne logo + "DM'den yazın 💬" + "Bilgi ve iletişim için DM üzerinden mesaj atabilirsiniz."
- Açıklamanın ilk satırı aranabilir anahtar kelime içersin (sektör + sorun: "Berberler için online randevu", "diş kliniği randevu sistemi"); sonra 1–2 cümle; sonra DM cümlesi; sonra yoruma davet eden kısa soru ("Hangisi tanıdık? 👇"); 4–6 hashtag (sektör etiketi + #randevusistemi #onlinerandevu #randevion).
- Kapak: `thumb_offset` kanca cümlesinin tam okunduğu ana denk gelsin (genelde 1500–2500 ms).
- Ölçüm sonrası: ilk 3 sn kaydırma oranı yüksekse kancayı güçlendir; ortalama izlenme düşükse kısalt; hangi sektör/format daha çok erişim ve DM getiriyorsa ona ağırlık ver, ama sektör çeşitliliğini koru. Dersleri data/learnings.md'ye yaz.

## Klasörler
- `content/YYYY-MM-DD/` — o günün dosyaları: `reel1/reel2.html` + `.mp4`, `p1.html` + `p1_N.jpg`, `music_specs.json`, `plan.json`. Her öğede `audience` (hedef sektör) alanı olsun.
- `plan.json` şeması: `{"date","status":"pending|approved|rejected","items":[{"slot":"08:00","kind":"story","file":"s1.jpg","topic":"...","media_id":null,"posted_at":null}, … {"slot":"19:00","kind":"reel","file":"reel.mp4","caption":"...","topic":"...","format":"..."}],"approved_at":null,"notes":""}`
- `data/insights/YYYY-MM-DD.json` — o günün paylaşımlarının ölçüm verisi.
- `data/learnings.md` — performanstan çıkan kısa dersler (hangi format/sektör/başlık tipi iyi gitti). Her optimizasyonda güncelle.

## Araçlar
```
npm install                                    # Outfit fontu (bir kez)
python3 tools/render.py story content/D/s1.html content/D/s1.jpg
python3 tools/render.py frames content/D/reel.html /tmp/reel 2,6,10,14   # önce kareleri kontrol et
python3 tools/render.py reel content/D/reel.html content/D/reel.mp4 16.5
```
HTML'ler `../../templates/base.css` ve `../../brand/logo-mark.png` yollarını kullanır. Render ettikten sonra görselleri açıp bak (taşma, üst üste binme, Türkçe karakter).
Commit kimliği: `git -c user.name=semih7 -c user.email=55798742+semih7@users.noreply.github.com commit …`; push: `git -c push.negotiate=true push origin main`.

## Instagram (Windsor.ai for Social Media bağlantısı)
- connector `instagram`, hesap `17841446208787430` (randevion).
- Post: tek görsel `create_image_post` `{"image_url": ".../content/D/p1_1.jpg", "caption": "..."}`; karusel `create_carousel_post` `{"image_urls": [".../p1_1.jpg", …], "caption": "..."}`.
- Reels: action `create_video_post`, params `{"video_url": ".../reel.mp4", "caption": "...", "share_to_feed": true, "thumb_offset": 2000, "trial_params": {"graduation_strategy": "SS_PERFORMANCE"}}`. 16 Aralık 2026'dan itibaren tüm Reels deneme Reels'i olarak yalnızca takip etmeyenlere gösterilir (kullanıcı isteği: amaç bizi bilmeyenlere ulaşmak); iyi performans gösterirse Instagram takipçilere de açar. Postlar normal yayınlanır.
- Paylaşmadan önce URL'nin yayında olduğunu doğrula (push'tan sonra 1–2 dk bekle). Dönen media id'yi `plan.json`'a yaz, commit et.
- Ölçüm: `get_data` ile Reels için media_reach, media_views, media_like_count, media_comments_count, media_saved, media_shares, media_reel_avg_watch_time, media_reel_skip_rate; story için story_reach, story_views, story_taps_forward, story_taps_back, story_exits, story_replies (story verisi 24 saatte silinir — süresi dolmadan kaydet). Hesap geneli: reach, views, accounts_engaged, follower_count.
- Windsor planı: `get_current_user`. Şu an deneme sürümü (30 gün, 10 Aralık 2026 civarı başladı). `is_paid` true olursa, plan adı değişirse ya da deneme bitimine 3 gün kala kullanıcıyı mutlaka uyar: kullanıcı ücret alınacaksa 3 gün önceden haber istiyor.
