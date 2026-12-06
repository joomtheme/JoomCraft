![JoomCraft — Build Joomla. Not AI Slop. | Joomla! Türkiye](assets/joomcraft-banner.svg)

# JoomCraft

**Build Joomla. Not AI Slop.**

JoomCraft, yapay zekâ kodlama ajanlarına sürdürülebilir, güvenli, erişilebilir ve özgün Joomla! siteleri ve eklentileri geliştirmeyi öğretmeyi amaçlayan, ajan bağımsız bir topluluk girişimidir.

**Durum:** Geliştirme / pre-alpha. Üç taslak skill, statik denetim aracı, başlangıç şablonu ve deneysel Docker/tarayıcı test altyapısı mevcut. Üretim veya CMS uyumluluğu henüz doğrulanmadı.

[English](README.md) · [Manifesto](MANIFESTO.md) · [Mimari](ARCHITECTURE.md) · [Yol haritası](ROADMAP.md) · [Katkı](CONTRIBUTING.md)

## İlk hedef

| Modül | Amaç |
| --- | --- |
| joomla-core | Sürüm duyarlı Joomla mimarisi ve API rehberi |
| joomla-design | Özgün tasarım, erişilebilirlik ve responsive düzen |
| joomla-template | Yerel Joomla şablonları, override ve varlık yönetimi |
| JoomLint | Statik analiz, kurulum ve tarayıcı denetimleri |

İlk hedef Joomla 5.4 ve 6.x sürümleridir. Kesin sürümler, PHP gereksinimleri ve ajan uyumluluğu testlerle belirlenecektir.

## Geliştirme araçları

- [JoomLint statik denetim motoru](packages/joomlint/)
- [JoomLint Browser Engine](packages/joomlint/browser/)
- [JoomLab test ortamı](docker/)
- [Starter şablon örneği](examples/templates/)
- [CI testleri](https://github.com/joomtheme/JoomCraft/actions)

## Proje geliştiricisi

**Joomla! Türkiye**  
https://joomlatr.org  
info@joomlatr.org

Türkiye'de doğdu. Dünya için geliştiriliyor.

Bağımsız topluluk girişimidir; Joomla çekirdeğinin bir dağıtımı veya resmî onay iddiası değildir. Tasarım kalite yaklaşımında [Hallmark](https://github.com/nutlope/hallmark) ilham kaynaklarından biridir.

Depodaki [LICENSE](LICENSE) dosyasına bakınız (GNU GPL sürüm 2). Üçüncü taraf geliştirme araçları kendi lisanslarına tabidir.
