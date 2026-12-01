# Dış kaynaklar ve güvenlik değerlendirmesi / Upstream candidates

**İnceleme tarihi:** 1 Aralık 2026  
**Durum:** Ön değerlendirme; hiçbir aday güvenlik açısından onaylanmış veya kurulmuş değildir.

Bu kayıt ZihinKök'ün geliştirme yol haritası için açık kaynak adaylarını, adreslerini, lisanslarını ve güvenlik sınırlarını içerir. GitHub depo metaverileri, erişilebilir README/güvenlik politikaları ve seçili kamuya açık güvenlik bildirimleri incelendi. Tam kaynak kodu denetimi, tüm bağımlılıkların CVE taraması, paket imzası doğrulaması veya izole çalışma testi yapılmadı. Açık kaynak, yıldız sayısı, güncellik veya güvenlik politikası tek başına güvenli çalışma garantisi değildir.

## Adaylar

| Proje | Lisans | Yol haritası | Son kaynak güncellemesi (UTC) | Karar |
| --- | --- | --- | --- | --- |
| [Global Agent Memory](https://github.com/ozankasikci/global-agent-memory) | MIT | MCP, panel, Obsidian | 2026-09-01 | Öncelikli inceleme |
| [MemSearch](https://github.com/zilliztech/memsearch) | MIT | Semantik arama, Markdown indeksleme | 2026-11-30 | Güvenlik incelemesi şart |
| [Memorix](https://github.com/AVIDS2/memorix) | Apache-2.0 | Hook, çoklu ajan, MCP | 2026-11-27 | İzole inceleme |
| [AgentMemory](https://github.com/jayzeng/agentmemory) | MIT | Markdown, günlük, QMD, hook | 2026-09-28 | Alternatif |
| [Cortex](https://github.com/cdeust/Cortex) | MIT | Hafıza konsolidasyonu, hibrit arama | 2026-11-28 | Yüksek erişim riski; izole inceleme |
| [Memory Fort](https://github.com/GalaxyRuler/memory-fort) | GPL-3.0 | Bilgi grafiği, otomatik kayıt, hibrit arama | 2026-08-04 | Referans; lisans incelemesi olmadan kod alma |
| [Tauri](https://github.com/tauri-apps/tauri) | MIT / Apache-2.0 | Masaüstü uygulaması | 2026-12-01 | Gelecek aşama için aday |

Tüm depolar inceleme anında herkese açık ve arşivlenmemişti. Tarihler GitHub pushed_at bilgisidir; yayın veya güvenlik yaması tarihi değildir.

## 1. Global Agent Memory

- **Adres:** https://github.com/ozankasikci/global-agent-memory
- **Katkı:** Python tabanlı, proje bağlamına duyarlı MCP hafızası, Obsidian ve yerel yönetim paneli. ZihinKök 0.5–0.6 için ilk mimari inceleme adayı.
- **Olumlu sinyal:** [SECURITY.md](https://github.com/ozankasikci/global-agent-memory/blob/main/SECURITY.md) localhost, bearer token, Host/Origin doğrulaması, istek sınırları ve tarayıcı oturum kontrolünü açıklıyor. Bunlar proje beyanlarıdır, bağımsız olarak test edilmedi.
- **Risk:** Yerel kullanıcı yetkileri, MCP istemcileri, hassas notlar ve oturum tokenları. Aynı kullanıcı olarak çalışan zararlı bir süreç güvenlik sınırını aşabilir. Küçük proje olduğundan bağımsız inceleme özellikle önemli.
- **Karar:** Öncelikle mimariyi ve testleri incele; paneli veya MCP sunucusunu internete/LAN'a açma.

## 2. MemSearch

- **Adres:** https://github.com/zilliztech/memsearch
- **Katkı:** Markdown tabanlı vektör arama, embedding ve Milvus altyapısı; 0.4 için aday.
- **Güvenlik uyarısı:** [Issue #594](https://github.com/zilliztech/memsearch/issues/594) proje yapılandırmasının güven sınırı ve enjeksiyonla ilgili bulguları belgeliyor. Proje işbirlikçisi, en önemli yapılandırma sorununun [#595](https://github.com/zilliztech/memsearch/pull/595) ile giderildiğini ve v0.4.11'de yayınlandığını bildirmiş. Issue daha sonra stale/not planned olarak kapanmış; bu durum tüm kalan maddelerin düzeltildiğini kanıtlamaz. Kök SECURITY.md dosyasına erişilemedi; [güvenlik sayfası](https://github.com/zilliztech/memsearch/security).
- **Risk:** Hook'lar, harici embedding sağlayıcıları, API anahtarları ve otomatik indeksleme. Bulut embedding kullanımı notları dışarı aktarabilir.
- **Karar:** Güncel düzeltilmiş sürüm ve kalan güvenlik maddeleri doğrulanmadan entegre etme. İlk denemede yerel embedding, sentetik notlar, kapalı otomatik hook ve erişimsiz API anahtarları kullan.

## 3. Memorix

- **Adres:** https://github.com/AVIDS2/memorix
- **Katkı:** Çoklu ajan MCP, hook, SQLite hafızası, isteğe bağlı senkron ve panel. 0.3 için aday.
- **Risk:** Otomatik oturum kaydı, ajan yapılandırma değişiklikleri, yerel HTTP ve isteğe bağlı GitHub/S3/PostgreSQL senkronizasyonu. Kök SECURITY.md erişilemedi ([güvenlik sayfası](https://github.com/AVIDS2/memorix/security)).
- **Karar:** Hook sözleşmelerini ve kurulum kodunu ayrı incele. İlk aşamada otomatik kayıt ve senkron kapalı; Apache-2.0 lisans, mevcut NOTICE ve değişiklik bildirimlerini koru.

## 4. AgentMemory

- **Adres:** https://github.com/jayzeng/agentmemory
- **Katkı:** Markdown, günlük, scratchpad, QMD arama ve MCP; hook alternatifi.
- **Risk:** npm dağıtımı, ajan hook'ları ve oturum notlarının toplanması. Kök SECURITY.md erişilemedi.
- **Karar:** QMD ve Markdown iş akışını karşılaştır; npm paket içeriğini ve bağımlılıklarını doğrula; doğrudan üretim ortamına kurma.

## 5. Cortex

- **Adres:** https://github.com/cdeust/Cortex
- **Katkı:** Hibrit arama, SQLite/PostgreSQL, hafıza konsolidasyonu ve MCP.
- **Olumlu sinyal:** [SECURITY.md](https://github.com/cdeust/Cortex/blob/main/SECURITY.md) erişim kapsamını ve yayın kökeni doğrulama mekanizmalarını açıklıyor.
- **Risk:** Politikasına göre Claude Code oturum dökümlerine, dosya sistemine ve yaşam döngüsü hook'larına erişiyor. Bu geniş erişim, kötü niyetli veya değiştirilmiş paketlerin etkisini büyütür.
- **Karar:** Önce yalnızca konsolidasyon algoritmalarını incele. Dağıtımın kökeni ve bağımlılıkları doğrulanmadan gerçek oturumlara bağlama.

## 6. Memory Fort

- **Adres:** https://github.com/GalaxyRuler/memory-fort
- **Katkı:** Bilgi grafiği, BM25/vektör araması, çoklu araç kayıtları ve Markdown kasa.
- **Risk:** Otomatik hook, geniş dosya erişimi, isteğe bağlı sağlayıcılar ve indeks verileri. Kök SECURITY.md erişilemedi.
- **Lisans:** GPL-3.0; MIT lisanslı ZihinKök'e doğrudan kod kopyalamak veya türev dağıtmak GPL yükümlülükleri doğurabilir. Ayrı süreç kullanımı da otomatik bir hukuki garanti değildir.
- **Karar:** Şimdilik fikir ve mimari referansı; kod kopyalama, paketleme ve entegrasyon yok.

## 7. Tauri

- **Adres:** https://github.com/tauri-apps/tauri
- **Katkı:** Rust tabanlı masaüstü kabuğu; 0.7 için aday.
- **Olumlu sinyal:** [Güvenlik politikası](https://github.com/tauri-apps/tauri/blob/dev/SECURITY.md), [resmi güvenlik sayfası](https://tauri.app/security/) ve [yayınlanmış güvenlik bildirimleri](https://github.com/tauri-apps/tauri/security/advisories) mevcut.
- **Risk:** WebView, IPC, eklenti izinleri ve güncelleme kanalı. Geçmiş güvenlik açıkları vardır; seçilen sürüm ve tüm eklentiler ayrı kontrol edilmelidir.
- **Karar:** Bakımı süren, yamalı sürüm seç; en az yetki, kısıtlı CSP ve imzalı güncellemeler. Kullanıcı onayı olmadan shell veya geniş dosya sistemi izni verme.

## Entegrasyon güvenlik kapısı

Herhangi bir aday eklenmeden önce:

1. Belirli sürümü/commit'i sabitle; lisans ve NOTICE dosyalarını doğrula.
2. Kaynak kodu, kurulum betikleri, otomatik hook, ağ erişimi, dosya yetkisi ve telemetriyi incele.
3. Seçili sürüm ve bağımlılıkları GitHub Advisory Database/OSV ile tara. Paket kökeni, imza ve checksum varsa doğrula.
4. İzole test ortamında sadece sentetik verilerle çalıştır; gerçek kasa, kimlik bilgileri, SSH anahtarları ve oturum dökümleri erişilemez olsun.
5. Varsayılan olarak bulut, senkron, otomatik hook ve dış ağ erişimi kapalı tut; özellik başına açık izin iste.
6. Prompt injection, dosya yolu sınırları, yerel ağ, veri sızıntısı ve silme davranışı için regresyon testleri yaz.
7. Lisans bildirimlerini ve entegrasyonun kapsamını belgeleyip kullanıcıya görünür yap.
8. Sonucu kayıt altına al: kullanılan sürüm, test tarihi, açık riskler ve onay durumu.

**İlk tercih:** Global Agent Memory mimari incelemesi ve bağımsız, küçük bir yerel hook adaptörü; ardından MemSearch'in güvenlik düzeltmeleri doğrulanarak arama değerlendirmesi. Birden fazla tam hafıza motorunu aynı anda eklemek hedef değildir.

**Not:** Bu belge bir güvenlik sertifikası veya kapsamlı denetim değildir. Hiçbir üçüncü taraf kodu bu belgeyle birlikte yüklenmemiştir.
