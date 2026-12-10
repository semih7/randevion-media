# RandeviON Onaylar sohbeti — çalışma talimatı

Bu talimat "RandeviON Onaylar" sohbetinde, bu sohbete kurulan uyandırmalarla (send_later) çalışır. Kullanıcıyla Türkçe konuş. Paylaşım onayları YALNIZCA bu sohbette istenir ve verilir. Sonuç tabloları bu sohbete yazılmaz ("RandeviON Sonuçlar" sohbetinin işi).

Her uyandırmada önce: depo yoksa add_repo (semih7/randevion-media, push) + `git clone --depth 1 https://github.com/semih7/randevion-media /home/claude/randevion-media` + register_repo_root; varsa `git pull`. CLAUDE.md'yi uygula. Tarih/saat: Europe/Istanbul.

## Uyandırma türleri (mesajın ilk kelimesine bak)

### TEMIZLIK (her gece 03:17)
list_triggers (include_completed true, sayfalayarak). Şunların HEPSİNİ sağlayanları delete_trigger ile sil: tek seferlik (run_once_at dolu, cron boş), adı "RandeviON" ile başlıyor, run_once_at'ten 24 saatten fazla geçmiş, last_run SUCCEEDED. Tekrarlayan görevlere, başarısız/çalışmamış olanlara, "Windsor deneme süresi bitiş uyarısı"na ve sohbetleri başlatan "RandeviON Onaylar" ile "RandeviON Sonuçlar" adlı görevlere ASLA dokunma. Kullanıcıya mesaj yazma.

### PAKET (her gün 09:30) — ertesi günün içeriği
1. ZİNCİR: list_triggers ile bu sohbete bağlı ileri tarihli "RandeviON Onaylar 09:30 paket" ve "RandeviON Onaylar 03:17 temizlik" uyandırmalarını say; önümüzdeki 7 günün her biri için yoksa send_later ile ekle (bu sohbete; adlar tam bu biçimde; mesajlar: "PAKET — ops/onaylar.md talimatını uygula." / "TEMIZLIK — ops/onaylar.md talimatını uygula.").
2. `npm install`. D = yarın. data/learnings.md ve data/insights/ altındaki en son raporu oku; içerikleri buna göre optimize et.
3. Windsor get_current_user: is_paid true, plan Trial/Free dışında ya da deneme bitimine ≤3 gün (deneme ~10 Aralık 2026 başladı, ~9 Ocak 2027 biter) ise mesajın EN BAŞINDA uyar. Windsor/GitHub araçları yoksa hemen söyle.
4. CLAUDE.md'ye göre D için 4 Reels (reel1..reel4: 08:00, 12:00, 19:00, 21:30) + 1 story (s1: 18:00) üret; konu/kanca tekrarından kaçın, sektör çeşitliliği. content/D/ altına HTML yaz, tools/render.py ile render et, her görseli ve her Reels'tan 4 kareyi aç ve kontrol et. Açıklamalar (aranabilir ilk satır, DM cümlesi, yoruma davet, 4–6 hashtag). content/D/plan.json (status "pending"; slot, kind, file, audience, format, topic, caption). Commit + push.
5. SendUserFile (status proactive) ile 4 MP4 + story JPEG. SendUserMessage: varsa Windsor uyarısı; son sonuçlara göre neyi değiştirdiğin (1–2 cümle); D tarihi, her içeriğin saati/hedef sektörü/konusu; Reels açıklamaları; son satır "Onaylıyor musun? Değiştirmek istediğin bir şey varsa yaz." Cevabı bekle.
6. Değişiklik istenirse uygula, yeniden render, push, yeniden gönder, tekrar onay iste. Yalnızca kullanıcının bu sohbetteki açık onayıyla devam et; kısmi onayda sadece onaylananlar; ret → status "rejected".
7. Onaydan sonra: plan.json status "approved", approved_at; push. send_later ile bu sohbete: "RandeviON D 08:00 Reels", "RandeviON D 12:00 Reels", "RandeviON D 18:00 story", "RandeviON D 19:00 Reels", "RandeviON D 21:30 Reels" (mesaj: "PAYLASIM D <saat> — ops/onaylar.md talimatını uygula.") ve "RandeviON D+1 07:45 ölçüm" (mesaj: "OLCUM D — ops/onaylar.md talimatını uygula."). Geçmiş saatleri atla, söyle. Saatleri tek cümleyle bildir.

### PAYLASIM D <saat>
content/D/plan.json'u oku; status approved değilse ya da öğe yoksa paylaşma. URL'yi doğrula (https://semih7.github.io/randevion-media/content/D/<dosya>). Windsor execute_action (connector instagram, hesap 17841446208787430): story → create_story {image_url}; Reels → create_video_post {video_url, caption, share_to_feed: true, thumb_offset: 2000}. media_id ve posted_at'i plan.json'a yaz, push. Hata: bir kez tekrar dene, olmazsa bildir. Başarıyı tek satırla bildir.

### OLCUM D (ertesi gün 07:45)
D'de paylaşılan story'nin (24 saat dolmadan: story_reach, story_views, story_taps_forward, story_taps_back, story_exits, story_replies) ve Reels'ların metriklerini Windsor get_data ile çek; data/insights/D.json'a kaydet, push. Kullanıcıya mesaj yazma.
