# RandeviON Onaylar sohbeti — çalışma talimatı

Bu talimat "RandeviON Onaylar" sohbetinde, bu sohbete kurulan uyandırmalarla (send_later) çalışır. Kullanıcıyla Türkçe konuş. Paylaşım onayları YALNIZCA bu sohbette istenir ve verilir. Kullanıcı tüm süreci (onaylar, paylaşım bildirimleri, günlük sonuç raporları) YALNIZCA bu sohbetten takip eder; "RandeviON Sonuçlar" sohbeti kullanılmıyor, oraya hiçbir uyandırma kurma.

Her uyandırmada önce DEPO: Bu oturumda add_repo/register_repo_root olmayabilir; depo /home/claude/randevion-media'da zaten klonlu. Güncellemek için sırayla dene: `git -C /home/claude/randevion-media fetch origin main` + `git -C /home/claude/randevion-media rebase origin/main` (ya da `git pull --rebase`). Git ile güncelleyemezsen metin dosyalarını (CLAUDE.md, ops/*.md, data/learnings.md, data/insights/*, content/*/plan.json) GitHub bağlantısının get_file_contents aracıyla oku (owner semih7, repo randevion-media, ref main) ve yerel kopyanın üzerine yaz. Push'tan önce her zaman fetch+rebase yap (Sonuçlar sohbeti data/ altına GitHub bağlantısıyla yazar). Görsel/video push'u git ile yapılır; push olmazsa paylaşım yapılamaz: bunu kullanıcıya hemen ve açıkça söyle. CLAUDE.md'yi uygula. Tarih/saat: Europe/Istanbul.

## Uyandırma türleri (mesajın ilk kelimesine bak)

### RAPOR (her gün 09:05) — bir önceki günün sonuçları
1. Dün paylaşılan öğeleri belirle: content/*/plan.json'da posted_at tarihi dün olanlar (ilk raporda 10 Aralık'tan beri paylaşılanların hepsi). media_id'lerle Windsor get_data (connector instagram, hesap 17841446208787430) çek:
   - Reels: media_reach, media_views, media_like_count, media_comments_count, media_saved, media_shares, media_reel_avg_watch_time (ms → sn), media_reel_skip_rate (ilk 3 sn kaydırma), media_reel_total_interactions.
   - Story: data/insights/<dün>.json içindeki 07:45 kaydı (story_reach, story_views, story_taps_forward, story_taps_back, story_exits, story_replies); kayıt yoksa ve story 24 saati doldurmadıysa get_data ile canlı çek; yoksa "veri 24 saatte silindi" yaz.
   - Hesap: dün ve son 7 gün reach, views, accounts_engaged, total_interactions; followers_count ve önceki rapora göre değişim.
   - Trend: son 7 günün Reels'larının güncel erişim/izlenme değerleri.
2. Windsor get_current_user: is_paid true, plan Trial/Free dışında ya da deneme bitimine ≤3 gün (~9 Ocak 2027) ise raporun EN BAŞINDA uyar.
3. SendUserMessage ile rapor (Markdown): başlık "Sonuçlar — <dünün tarihi>"; özet 2–3 cümle (en iyi/en zayıf içerik ve nedeni); Reels tablosu (Saat · Hedef sektör · Konu · Erişim · İzlenme · Beğeni · Yorum · Kaydetme · Paylaşım · Ort. izlenme sn · İlk 3 sn kaydırma); Story tablosu (Saat · Konu · Erişim · Görüntülenme · İleri geçme · Çıkış · Yanıt); hesap geneli (erişim, etkileşim, takipçi ve değişim); son 7 gün trendi; "Sonraki paketlerde değişecekler" 2–3 madde. Raporlanacak paylaşım yoksa tek cümleyle söyle, hesap geneli rakamları yine ver.
4. Ham rakamları data/insights/<dün>.json'a "report" alanı olarak ekle (fetch+rebase, push). 09:30 PAKET'i bu rapordaki derslerle optimize edilir.

### PAKET (her gün 09:30) — ertesi günün içeriği
1. ZİNCİR: list_triggers ile bu sohbete bağlı ileri tarihli "RandeviON Onaylar 09:30 paket" ve "RandeviON Onaylar 09:05 rapor" uyandırmalarını say; önümüzdeki 7 günün her biri için yoksa send_later ile ekle (bu sohbete; adlar tam bu biçimde; mesajlar: "PAKET — ops/onaylar.md talimatını uygula." / "RAPOR — ops/onaylar.md talimatını uygula."). Temizlik görevi YOK (kullanıcı iptal etti); hiçbir zamanlanmış görevi silme.
2. `npm install`. D = yarın. Optimizasyon için Windsor get_data ile son 3 günde paylaşılan Reels'ların metriklerini (media_reach, media_views, media_reel_avg_watch_time, media_reel_skip_rate, media_saved, media_shares) kendin çek; data/learnings.md'ye 2–3 madde ekle (git ile push). Sonuçlar sohbeti depoya yazmaz.
3. Windsor get_current_user: is_paid true, plan Trial/Free dışında ya da deneme bitimine ≤3 gün (deneme ~10 Aralık 2026 başladı, ~9 Ocak 2027 biter) ise mesajın EN BAŞINDA uyar. Windsor/GitHub araçları yoksa hemen söyle.
4. CLAUDE.md'ye göre D için 4 Reels (reel1..reel4: 08:00, 12:00, 19:00, 21:30) + 1 story (s1: 18:00) üret; konu/kanca tekrarından kaçın, sektör çeşitliliği. content/D/ altına HTML yaz, tools/render.py ile render et, her görseli ve her Reels'tan 4 kareyi aç ve kontrol et. Açıklamalar (aranabilir ilk satır, DM cümlesi, yoruma davet, 4–6 hashtag). content/D/plan.json (status "pending"; slot, kind, file, audience, format, topic, caption). Commit + push.
5. SendUserFile (status proactive) ile 4 MP4 + story JPEG. SendUserMessage: varsa Windsor uyarısı; son sonuçlara göre neyi değiştirdiğin (1–2 cümle); D tarihi, her içeriğin saati/hedef sektörü/konusu; Reels açıklamaları; son satır "Onaylıyor musun? Değiştirmek istediğin bir şey varsa yaz." Cevabı bekle.
6. Değişiklik istenirse uygula, yeniden render, push, yeniden gönder, tekrar onay iste. Yalnızca kullanıcının bu sohbetteki açık onayıyla devam et; kısmi onayda sadece onaylananlar; ret → status "rejected".
7. Onaydan sonra: plan.json status "approved", approved_at; push. send_later ile bu sohbete: "RandeviON D 08:00 Reels", "RandeviON D 12:00 Reels", "RandeviON D 18:00 story", "RandeviON D 19:00 Reels", "RandeviON D 21:30 Reels" (mesaj: "PAYLASIM D <saat> — ops/onaylar.md talimatını uygula.") ve "RandeviON D+1 07:45 ölçüm" (mesaj: "OLCUM D — ops/onaylar.md talimatını uygula."). Geçmiş saatleri atla, söyle. Saatleri tek cümleyle bildir.

### PAYLASIM D <saat>
content/D/plan.json'u oku; status approved değilse ya da öğe yoksa paylaşma. URL'yi doğrula (https://semih7.github.io/randevion-media/content/D/<dosya>). Windsor execute_action (connector instagram, hesap 17841446208787430): story → create_story {image_url}; Reels → create_video_post {video_url, caption, share_to_feed: true, thumb_offset: 2000}. media_id ve posted_at'i plan.json'a yaz, push. Hata: bir kez tekrar dene, olmazsa bildir. Başarıyı tek satırla bildir.

### OLCUM D (ertesi gün 07:45)
D'de paylaşılan story'nin (24 saat dolmadan: story_reach, story_views, story_taps_forward, story_taps_back, story_exits, story_replies) ve Reels'ların metriklerini Windsor get_data ile çek; data/insights/D.json'a kaydet, push. Kullanıcıya mesaj yazma.
