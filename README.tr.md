![JoomCraft — Build Joomla. Not AI Slop. | Joomla! Türkiye](assets/joomcraft-banner.svg)

# JoomCraft

**Build Joomla. Not AI Slop.**

JoomCraft, yapay zekâ kodlama ajanlarına sürdürülebilir, güvenli, erişilebilir ve özgün Joomla! siteleri ve eklentileri geliştirmeyi öğretmeyi amaçlayan, ajan bağımsız bir topluluk girişimidir.

**Durum:** Geliştirme / pre-alpha; yayın beklemede. Yedi taslak skill, proje bazlı kurulum aracı, starter ve notice örnekleri, üç özgün Joomla şablonu ve iki dilli statik galeri önizlemesi mevcut. Joomla 5.4.12 ve 6.2.2 örnek matrisi başarılı; [son kalite denetimine](docs/release/final-quality-audit.md) bakınız. Genel uyumluluk, üretime hazır olma, güvenlik veya WCAG sertifikası iddiası yoktur.

[English](README.md) · [Manifesto](MANIFESTO.md) · [Mimari](ARCHITECTURE.md) · [Yol haritası](ROADMAP.md) · [Katkı](CONTRIBUTING.md)

## İlk hedef

| Modül | Amaç |
| --- | --- |
| joomla-core | Sürüm duyarlı Joomla mimarisi ve API rehberi |
| joomla-design | Özgün tasarım, erişilebilirlik ve responsive düzen |
| joomla-template | Yerel Joomla şablonları, override ve varlık yönetimi |
| JoomLint | Statik analiz, kurulum ve tarayıcı denetimleri |
| joomla-critic (JoomCritic) | Kanıta dayalı bağımsız tasarım değerlendirmesi |
| joomla-component, joomla-module, joomla-plugin (JoomForge) | Yerel Joomla eklenti geliştirme |

Doğrulanmış tarihsel test ortamı: Joomla 5.4.12 / PHP 8.3.37 ve Joomla 6.2.2 / PHP 8.4.28, MariaDB 11.4.14, Linux/amd64. Diğer sürümler ve platformlar doğrulanmadı.

## Skill kurulumu (geliştirme önizlemesi)

İncelediğiniz yerel JoomCraft kopyasında `python3 scripts/install.py install --agent codex --project /path/to/project` komutunu çalıştırın. Diğer hedefler için `claude` veya `cursor`, önizleme için `--dry-run` kullanabilirsiniz. Mevcut skill dosyalarının üzerine yazılmaz. [Kurulum rehberi](scripts/README.md). Windows saha denemesinde çalışma dizini düzeltildikten sonra Codex yedi skill'i de bildirdi; yerel istemci keşif kayıtları henüz doğrulanmadı.

[Ajan doğrulama protokolü](docs/agent-validation/README.md) — istemci başına dokuz salt okunur test; resmî istemci doğrulaması henüz tamamlanmadı.

## İlk saha denemesi

[Windows / Codex / JoomLab saha raporu](docs/agent-validation/field-trials/2026-12-07-windows-codex.md) (7 Aralık 2026): üretilen Joomla modülü izole Joomla 6.2.2 imaj ortamında kuruldu; düz metin karakter kaybı yeniden üretildi, düzeltildi, yükseltme ve kaldırma gözlemlendi. Bu çalışma keşif amaçlı manuel kanıttır; tam uyumluluk veya karşılaştırmalı benchmark sonucu değildir.

## Geliştirme araçları

- [JoomLint statik denetim motoru](packages/joomlint/)
- [JoomLint Browser Engine](packages/joomlint/browser/)
- [JoomCritic tasarım değerlendirme skill'i](skills/joomla-critic/)
- [JoomForge eklenti skill'leri ve duyuru modülü](examples/extensions/) — taslak; modül örneği iki hedefte de entegrasyon testini geçti ([CI](https://github.com/joomtheme/JoomCraft/actions/runs/47652283574))
- [JoomBench karşılaştırma araçları](benchmarks/) — eşleştirilmiş planlama ve sonuç hesaplama; henüz karşılaştırmalı deneme yok
- [İlk başarılı entegrasyon testi](https://github.com/joomtheme/JoomCraft/actions/runs/47650577885)
- [JoomLab test ortamı](docker/)
- [Yerel şablon örnekleri](examples/templates/) — starter, Editorial, Institutional, Documentation
- [İki dilli Showcase önizlemesi](showcase/) — gerçek CI ekran görüntülerinden statik galeri; canlı demo veya yayın değil
- [CI testleri](https://github.com/joomtheme/JoomCraft/actions)

## Sürüm hazırlıkları

Önerilen ilk sürüm: v0.1.0-alpha.1 (henüz yayımlanmadı). [Değişiklik günlüğü](CHANGELOG.md) · [Güvenlik politikası](SECURITY.md) · [Aday paketleme ve yayın kontrol listesi](docs/release/README.md). CI aday ZIP dosyaları yayınlanmış sürüm değildir; yeşil CI tek başına yayın onayı anlamına gelmez.

## Proje geliştiricisi

**Joomla! Türkiye**  
https://joomlatr.org  
info@joomlatr.org

Türkiye'de doğdu. Dünya için geliştiriliyor.

Bağımsız topluluk girişimidir; Joomla çekirdeğinin bir dağıtımı veya resmî onay iddiası değildir. Tasarım kalite yaklaşımında [Hallmark](https://github.com/nutlope/hallmark) ilham kaynaklarından biridir.

Depodaki [LICENSE](LICENSE) dosyasına bakınız (GNU GPL sürüm 2). Üçüncü taraf geliştirme araçları kendi lisanslarına tabidir.
