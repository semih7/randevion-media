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
- Story: 1080×1920 JPEG. Metin üst 230 px ve alt 300 px dışında. Altta logo + wordmark ("Randevi" + gradyan "ON") ve sağda `randevion.com.tr` (22:00 story'sinde `@randevion`).
- Reels: 1080×1920 MP4, 30 fps, 14–20 sn, `window.render(t)` ile deterministik animasyon, sahneler arası örtüşen geçiş. Sessiz ses kanalı eklenir (kullanıcı müziği uygulamadan ekleyebilir). Son sahne logo + DM çağrısı.
- Her gün yeni HTML yaz; örneklerin yapısını ve sınıflarını kopyala, içeriği değiştir. Aynı başlık/kurgu tekrar etmesin.

## Günlük şablon
| Saat (İstanbul) | Tür | Rol |
|---|---|---|
| 08:00 | Story 1 | İşletme ipucu (boş saat, hatırlatma, iptal, müşteri deneyimi…) |
| 12:00 | Story 2 | Özellik tanıtımı — 7 özellik sırayla: randevu linki, konumlu onay maili, mail+WhatsApp hatırlatma, akıllı takvim, personel ve şube, müşteri kartı ve raporlar, uygulama indirmeden randevu |
| 18:00 | Story 3 | Sektöre özel — 9 sektör sırayla: kuaför, berber, güzellik salonu, diş kliniği, diyetisyen, psikolog, pilates/yoga, spa, veteriner |
| 19:00 | Reels | Haftanın gününe göre format (aşağıda) |
| 22:00 | Story 4 | DM çağrısı ya da soru story'si (dönüşümlü) |

Reels formatları: Pzt Problem→Çözüm · Salı Müşterinin gözünden (linkten onay mailine akış, uygulama gibi gösterme) · Çar Sektöre özel (o haftanın sektörü) · Per Özellik yakın plan · Cum Önce/Sonra (RandeviON'suz ve RandeviON'lu bir gün) · Cmt SSS ("Müşterim uygulama indirmek zorunda mı?" vb.) · Paz Marka/çağrı (Takviminiz kendini doldursun + DM).

Reels açıklaması: 2–3 kısa cümle + DM çağrısı + 4–6 Türkçe hashtag (#randevusistemi #onlinerandevu #randevion + sektör etiketi).

Rotasyon için `content/*/plan.json` dosyalarındaki geçmiş konulara bak; son 30 günde kullanılan başlık ve kurguları tekrar etme.

## Klasörler
- `content/YYYY-MM-DD/` — o günün dosyaları: `s1.html…s4.html`, `reel.html`, `s1.jpg…s4.jpg`, `reel.mp4`, `plan.json`.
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
- Story: `execute_action` action `create_story`, params `{"image_url": "https://semih7.github.io/randevion-media/content/D/s1.jpg"}`.
- Reels: action `create_video_post`, params `{"video_url": ".../reel.mp4", "caption": "...", "share_to_feed": true, "thumb_offset": 1500}`.
- Paylaşmadan önce URL'nin yayında olduğunu doğrula (push'tan sonra 1–2 dk bekle). Dönen media id'yi `plan.json`'a yaz, commit et.
- Ölçüm: `get_data` ile Reels için media_reach, media_views, media_like_count, media_comments_count, media_saved, media_shares, media_reel_avg_watch_time, media_reel_skip_rate; story için story_reach, story_views, story_taps_forward, story_taps_back, story_exits, story_replies (story verisi 24 saatte silinir — süresi dolmadan kaydet). Hesap geneli: reach, views, accounts_engaged, follower_count.
- Windsor planı: `get_current_user`. Şu an deneme sürümü (30 gün, 10 Aralık 2026 civarı başladı). `is_paid` true olursa, plan adı değişirse ya da deneme bitimine 3 gün kala kullanıcıyı mutlaka uyar: kullanıcı ücret alınacaksa 3 gün önceden haber istiyor.
