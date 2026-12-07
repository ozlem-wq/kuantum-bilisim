# Qiskit örnekleri

Kuantum devrelerini önce kâğıtta çözüp durum vektörünü Qiskit ile doğruladığım haftalık çalışmalar.

## Dosyalar

| Dosya | İçerik |
|---|---|
| `adim1.py` | Tek kübit: `x`, `h`, durum vektörünü yazdırma |
| `adim2.py` | İki kübit: `h` + `cx` ile Bell durumu |
| `adim3_adim_adim.py` | Her kapıdan sonra vektörü yazdırma (kâğıtla karşılaştırma için) |
| `yardimci.py` | `ket(qc)`: vektörü \|00⟩ biçiminde yazar |
| `hata-defteri.md` | Kâğıt ile Qiskit'in tutmadığı adımların kaydı |

## Kurulum ve çalıştırma

```
uv venv .venv
uv pip install --python .venv/bin/python qiskit
export PYTHONPATH=$PWD/.venv/lib/python3.14/site-packages
python3 adim1.py
```

## Not: kübit sıralaması

Qiskit'te kübit 0 etiketin en sağındaki bittir (|q2 q1 q0⟩). Birçok ders kitabı kübit 0'ı solda yazar. Kâğıttaki sonuç ile Qiskit arasındaki sapmanın ilk nedeni genelde budur.
