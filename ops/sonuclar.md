# RandeviON Sonuçlar sohbeti — çalışma talimatı

Bu talimat "RandeviON Sonuçlar" sohbetinde, bu sohbete kurulan uyandırmalarla (send_later) çalışır. Kullanıcıyla Türkçe konuş. Burada içerik üretilmez, paylaşım yapılmaz, onay istenmez (o iş "RandeviON Onaylar" sohbetinde).

DEPO ERİŞİMİ: Bu sohbette git kullanma (git pull bu oturumda engellenebiliyor). Depoyu YALNIZCA GitHub bağlantısının araçlarıyla oku ve yaz (owner semih7, repo randevion-media, branch main): okumak için get_file_contents (klasör listesi için path "content" vb.), yazmak için create_or_update_file (var olan dosyada önce get_file_contents ile sha al) ya da birden çok dosya için push_files. Yalnızca metin dosyalarına (data/, content/*/plan.json) yaz. GitHub araçları yoksa bunu raporun başında açıkça söyle ve raporu yine Windsor verisiyle gönder. CLAUDE.md'yi bu yolla oku. Tarih/saat: Europe/Istanbul.

### RAPOR (her gün 09:05) — bir önceki günün sonuçları
1. ZİNCİR: list_triggers ile bu sohbete bağlı ileri tarihli "RandeviON Sonuçlar 09:05 rapor" uyandırmalarını say; önümüzdeki 7 günün her biri için yoksa send_later ile ekle (bu sohbete; ad tam bu biçimde; mesaj: "RAPOR — ops/sonuclar.md talimatını uygula.").
2. Dün (ve raporlanmamış daha eski günler) paylaşılan her öğe için content/*/plan.json'daki media_id'lerle Windsor get_data (connector instagram, hesap 17841446208787430) çek:
   - Reels: media_reach (erişim), media_views (izlenme), media_like_count, media_comments_count, media_saved, media_shares, media_reel_avg_watch_time (ms → sn), media_reel_skip_rate (ilk 3 sn kaydırma), media_reel_total_interactions.
   - Story: data/insights/<gün>.json içindeki 07:45 kaydı (get_file_contents ile) (story_reach, story_views, story_taps_forward, story_taps_back, story_exits, story_replies); yoksa "veri 24 saatte silindi" yaz.
   - Hesap: dün ve son 7 gün reach, views, accounts_engaged, total_interactions; followers_count (bugün) ve önceki rapordaki takipçi sayısına göre değişim; follower_count (yeni takipçi, varsa).
   - Trend: son 7 günün Reels'larının güncel erişim/izlenme değerleri.
3. data/insights/rapor-YYYY-MM-DD.json'a kaydet (takipçi sayısı dahil). data/learnings.md'ye 2–4 madde ekle: hangi format, hedef sektör, kanca ve saat iyi/kötü gitti; Onaylar paketi bunu okuyup optimize eder. Raporlananları plan.json'da "reported": true yap. Hepsini GitHub bağlantısıyla yaz (push_files ile tek commit).
4. SendUserMessage ile rapor (Markdown):
   - Başlık: "Sonuçlar — <dünün tarihi>". Windsor get_current_user: is_paid true, plan Trial/Free dışında ya da deneme bitimine ≤3 gün (~9 Ocak 2027) ise EN BAŞTA uyar.
   - Özet: 2–3 cümle (en iyi ve en zayıf içerik, nedeni).
   - Reels tablosu: Saat · Hedef sektör · Konu · Erişim · İzlenme · Beğeni · Yorum · Kaydetme · Paylaşım · Ort. izlenme (sn) · İlk 3 sn kaydırma.
   - Story tablosu: Saat · Konu · Erişim · Görüntülenme · İleri geçme · Çıkış · Yanıt.
   - Hesap geneli: erişim, etkileşim, takipçi (sayı ve değişim).
   - Son 7 gün trendi: kısa tablo ya da 2–3 cümle.
   - "Sonraki paketlerde değişecekler": 2–3 madde.
   Raporlanacak paylaşım yoksa tek cümleyle söyle, hesap geneli rakamları yine ver.
5. Sonra kullanıcının sorularını bekle ve bu sohbette yanıtla; istenirse ek analiz yap.
