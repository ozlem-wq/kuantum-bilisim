# Kuantum Bilişim

Fırat Üniversitesi Yazılım ve Bilişim Enstitüsü, Kuantum Bilişimi Anabilim Dalı yüksek lisans sürecinde ürettiğim ödevler, ders notları, projeler ve kod çalışmalarının toplandığı depo.

**Özlem ALTINTAŞ** · Öğrenci No: 261586010 · 2026–

## Dizin yapısı

```
kuantum-bilisim/
├── dersler/                       Ders bazlı materyaller
│   ├── kuantum-bilisimi/          Kuantum Bilişimi dersi (Doç. Dr. Seda HEKİM)
│   │   ├── odevler/               Teslim edilen ödevler (tarih-konu klasörleri)
│   │   └── notlar/                Ders notları ve özetler
│   └── kuantum-yazilim-gelistirme/  Kuantum yazılım geliştirme dersi
│       ├── notlar/                Hafta 1–4 ders belgeleri
│       └── sorular/               Sorular ve ders notlarına göre çözümler
├── projeler/                      Dönem / bitirme projeleri
├── kodlar/                        Kod çalışmaları
│   └── qiskit-ornekleri/          Qiskit ile devre, simülasyon ve gürültü örnekleri
└── kaynaklar/                     Okuma listeleri ve kaynakçalar
```

## İçerik

| Tarih | Tür | Başlık | Konum |
|---|---|---|---|
| Ekim 2026 | Araştırma ödevi | Kuantum Bilişimin Temelleri: Klasik ve Kuantum Bilgi, Karmaşıklık Kuramları, Kopyalanamama Teoremi ve Dekoherans Modelleri | [`dersler/kuantum-bilisimi/odevler/2026-guz-arastirma-odevi/`](dersler/kuantum-bilisimi/odevler/2026-guz-arastirma-odevi/) |
| Ekim 2026 | Sunum | QuFeX (Jain ve Kalev, QST 2026): CNN–QCNN animasyonu ve açık erişim makale PDF’i | [`dersler/kuantum-bilisimi/qufex-sunum/`](dersler/kuantum-bilisimi/qufex-sunum/) |
| Ekim 2026 | Kaynakça | Yukarıdaki ödevin DOI doğrulamalı 79 kaynaklık IEEE kaynakçası | [`kaynaklar/kaynakca_arastirma_odevi_2026.md`](kaynaklar/kaynakca_arastirma_odevi_2026.md) |
| Kasım 2026 | Ders notu | Kuantum yazılım geliştirme, Hafta 1–4 belgeleri, sorular ve çözümler | [`dersler/kuantum-yazilim-gelistirme/`](dersler/kuantum-yazilim-gelistirme/) |

## Adlandırma kuralları

- Ödev klasörleri: `YYYY-donem-konu` (örn. `2026-guz-arastirma-odevi`)
- Teslim dosyaları: `Konu_Ad_Soyad_OgrenciNo.pdf`
- Kod dosyaları: küçük harf, alt çizgi (`sekiller_uret.py`)
- Her ödev klasöründe kısa bir `README.md` (konu, teslim bilgisi, içerik, yeniden üretme adımları)

## Ortam

Kod örnekleri Python 3.12 ile yazılmıştır. Şekil üretimi için `numpy` ve `matplotlib`; devre örnekleri için `qiskit` gerekir.

```bash
python -m venv .venv && source .venv/bin/activate
pip install numpy matplotlib qiskit
```
