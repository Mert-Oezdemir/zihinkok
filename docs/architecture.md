# Mimari

Kod deposu paylaşılabilir; çalışma kasası kişiseldir. Varsayılan kasa ~/.zihinkok:

```
AGENTS.md
CLAUDE.md
GEMINI.md
core/profile.md
memory/
projects/
skills/
receipts/
workflows/
integrations/
```

CLI yalnızca yerel dosya işlemleri yapar; ağ isteği veya model çağrısı yapmaz. Arama, Markdown dosyalarında büyük/küçük harften bağımsız metin eşleşmesine dayanır. Ajanlar yalnızca görev için gereken kayıtları okumalıdır. Görev kayıtları otomatik olarak kalıcı kurala dönüşmez; kullanıcı onayıyla terfi ettirilmelidir.

Üçüncü taraf Core şablonu kaynak bildirimiyle ayrı tutulur. Gelecekteki import ve hook özellikleri için ayrı testler gereklidir.

0.2: `context` sıralaması başlık eşleşmelerine ek ağırlık verir; `promote` yalnızca kullanıcının yazdığı ve onayladığı dersi kaydeder. `import-avenox` Markdown verisini kaynak klasörden ayrı kasaya kopyalar; yapılandırma veya hook çalıştırmaz.
