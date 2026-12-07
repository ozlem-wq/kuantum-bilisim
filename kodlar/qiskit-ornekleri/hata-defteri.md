# Haftalık devre hata defteri

Her hafta: kaynaktan bir devre seç → durum vektörünü kâğıtta çöz → Qiskit ile karşılaştır → tutmayan ilk adımı buraya yaz.

Neden sütunu için üç seçenek: **sıralama**, **işaret/faz**, **yanlış kapı** (CNOT'ta kontrol/hedef karışması dahil).

| Hafta | Devre (kaynak) | Hangi adımda tutmadı | Kâğıttaki | Qiskit'teki | Neden |
|---|---|---|---|---|---|
| 1 | Bell: `h(0)`, `cx(0,1)` ([AI Terakoya, Bölüm 3](https://yusukehashimotolab.github.io/AI-Knowledge-Notes/knowledge/en/QC/quantum-computing-introduction/chapter-3.html), [Qiskit Textbook](https://github.com/Qiskit/textbook/blob/main/notebooks/ch-gates/multiple-qubits-entangled-states.ipynb)) | H(0) sonrası | (0.707, 0, 0.707, 0) | [0.707, 0.707, 0, 0] | Sıralama: kaynak kübit 0'ı solda yazıyor, Qiskit sağda. Son durum iki yazımda da aynı. |
