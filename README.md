# ZihinKök

**Yapay zekân değişir, hafızan sende kalır.**

Modelden bağımsız, Markdown tabanlı kişisel yapay zekâ hafızası. ZihinKök; notları, proje kararlarını, tercihleri ve tamamlanan görevleri ayrı bir yerel kasada saklar.

[English](README.en.md) · [Mimari](docs/architecture.md) · [Güvenlik](SECURITY.md) · [Yol haritası](ROADMAP.md)

## Sürüm 0.2.0

- Python 3.10+ ile bağımlılıksız komut satırı aracı.
- Markdown kasa oluşturma, not ekleme, metin arama ve görev kaydı.
- Claude Code, Codex ve Gemini için çalışma talimatı dosyaları.
- Obsidian ile açılabilen yerel kasa.
- Avenox Beyin'in MIT lisanslı Core şablonu, kaynak ve lisansıyla birlikte sunulur.

```mermaid
flowchart TD
  A[Kullanıcı] --> B[AI ajanı]
  B --> C[Yerel Markdown kasası]
  C --> B
  B --> D[Görev kaydı ve doğrulanmış öğrenimler]
  D --> C
```

## Kurulum

```sh
git clone https://github.com/Mert-Oezdemir/zihinkok.git
cd zihinkok
python3 zihinkok.py init
python3 zihinkok.py note "Proje fikri" "Markdown tabanlı hafıza"
python3 zihinkok.py search "hafıza"
python3 zihinkok.py receipt "İlk kurulum" "Kasa oluşturuldu."
python3 zihinkok.py doctor
```

Windows'ta gerekirse `python3` yerine `py -3` kullanın. Varsayılan kasa `~/.zihinkok` dizinindedir. Başka bir dizin için komuttan önce `--vault /path/to/vault` verin. Kişisel verilerinizi herkese açık bir Git deposuna koymayın.

## Ajanlarla çalışma

Kasanızı Claude Code, Codex veya Gemini CLI'da çalışma dizini olarak açın. Oluşturulan `AGENTS.md`, `CLAUDE.md` ve `GEMINI.md` dosyaları ortak kuralları sağlar. Ajanın ilgili notları okumasını ve görev sonunda doğrulanmış öğrenimleri kaydetmesini isteyin. Bu sürümde otomatik hook entegrasyonu yoktur; kurallara uyum ajana bağlıdır.

Obsidian'da Open folder as vault seçeneği ile aynı klasörü açabilirsiniz. Obsidian zorunlu değildir.

## Gizlilik

Kasa yereldir; ancak bulut modelleri okudukları içeriği sağlayıcılarına gönderebilir. Parola, API anahtarı ve hassas kişisel verileri kaydetmeyin. `.gitignore` tek başına güvenlik garantisi değildir.

## Kaynak ve lisans

ZihinKök, [Avenox Beyin](https://github.com/avenoxai/avenoxbeyin) projesinden ilham alan bağımsız bir başlangıç uygulamasıdır; upstream'in tam kopyası veya resmi devamı değildir. [Orijinal Core şablonu](third_party/avenox/Core.md) ve [Avenox MIT lisansı](third_party/avenox/LICENSE) korunmuştur. Ayrıntılar: [NOTICE](NOTICE.md).

ZihinKök kodu: [MIT](LICENSE).

## Testler

```sh
python3 -m unittest discover -s tests -v
```

## 0.2: Bağlam, onaylı öğrenme ve içe aktarma

```sh
python3 zihinkok.py context "proje kararları" --limit 5
python3 zihinkok.py promote receipts/ornek.md "Ders" "Doğrulanmış öğrenim" --approve
python3 zihinkok.py import-avenox /path/to/old-vault
python3 zihinkok.py import-avenox /path/to/old-vault --apply
```

İlk komut kelime eşleşmesiyle notları sıralar (anlamsal arama değildir). İkinci komutta kendi görev kaydınızın gerçek yolunu kullanın; yalnızca açıkça onaylanan öğrenim beceri olarak saklanır. İçe aktarma önce dosya yollarını önizler, yalnızca `--apply` verilirse Markdown notlarının kopyalarını oluşturur. Gizli klasörler, bağlantılar, yaygın ajan talimat dosyaları, çalıştırılabilir dosyalar ve 256 KiB üzeri notlar atlanır. Bu bir tam Avenox yapılandırma dönüşümü değildir; aktarılan notlar güvenilmeyen veri olarak işaretlenir. Önce yedek alın ve hassas bilgileri ayıklayın.

Mevcut 0.1 kasalarınız için kodu güncellemek yeterlidir; `init` mevcut profil ve talimatları değiştirmez.

## Dış kaynak adayları

[Geliştirme kaynakları ve güvenlik ön değerlendirmesi](docs/upstream-security-review.md): açık kaynak repo adresleri, lisansları, kullanım amaçları, bilinen riskler ve entegrasyon şartları. Listelenen projeler henüz kurulmadı veya güvenlik açısından onaylanmadı.
