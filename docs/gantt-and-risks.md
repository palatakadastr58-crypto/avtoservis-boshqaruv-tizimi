# WBS, Gantt jadvali va Risk registri (L4)

**Loyiha nomi:** Avtoservis boshqaruv tizimi (`avtoservis-boshqaruv-tizimi`)  
**Talaba:** Juraqulov Bunyod (234-guruh)  
**OTM:** Abu Rayhon Beruniy nomidagi Urganch davlat universiteti  
**Sana:** 10.12.2026  

---

## 1. WBS (Work Breakdown Structure) va Gantt jadvali (Reja: 25 ish kuni)

| Kod | Vazifa nomi | Mas'ul | Davomiylik | Boshlanish | Tugash | Bog'liqlik | Kritik yo'l |
|---|---|---|---|---|---|---|---|
| `W1` | Talablarni yig'ish, Xartiya va TZ tuzish | Juraqulov Bunyod (PM) | 3 kun | 1-kun (10.12) | 3-kun (12.12) | — | **Ha** |
| `M1` | **Milestone 1: Talablar va TZ tasdiqlandi** | Juraqulov Bunyod (PM) | 0 kun | 3-kun (12.12) | 3-kun (12.12) | `W1 (FS)` | **Ha** |
| `W2` | Ma'lumotlar bazasi (ER-sxema) loyihalash | Backend dasturchi | 2 kun | 4-kun (13.12) | 5-kun (14.12) | `W1 (FS)` | **Ha** |
| `W3` | UI/UX sahifalar maketini chizish | Frontend / UI | 5 kun | 4-kun (13.12) | 8-kun (17.12) | `W1 (FS)` | Yo'q (4 kun zaxira) |
| `W4` | Backend: Login, Mijozlar va Avtomobillar API | Backend dasturchi | 4 kun | 6-kun (15.12) | 9-kun (18.12) | `W2 (FS)` | **Ha** |
| `W5` | Backend: Buyurtma-naryad va Ehtiyot qismlar ombori | Backend dasturchi | 5 kun | 10-kun (19.12) | 14-kun (23.12) | `W4 (FS)` | **Ha** |
| `W6` | Backend: To'lovlar, chek va hisobot moduli | Backend dasturchi | 3 kun | 15-kun (24.12) | 17-kun (26.12) | `W5 (FS)` | **Ha** |
| `W7` | Frontend sahifalarni yaratish (HTML/CSS/JS) | Frontend / UI | 5 kun | 9-kun (18.12) | 13-kun (22.12) | `W3 (FS)` | Yo'q (4 kun zaxira) |
| `W8` | Frontend va Backend integratsiyasi | Backend + Frontend | 3 kun | 18-kun (27.12) | 20-kun (29.12) | `W6 (FS), W7 (FS)` | **Ha** |
| `W9` | Tizimni testlash (15 mijoz, 20 avto, 25 buyurtma) | QA / Tester | 3 kun | 21-kun (30.12) | 23-kun (01.01) | `W8 (FS)` | **Ha** |
| `W10` | Xatolarni tuzatish, hujjatlar va yakuniy Demo | Juraqulov Bunyod (PM) | 2 kun | 24-kun (02.01) | 25-kun (03.01) | `W9 (FS)` | **Ha** |
| `M2` | **Milestone 2: MVP topshirildi (Deadline)** | Juraqulov Bunyod (PM) | 0 kun | 25-kun (03.01) | 25-kun (03.01) | `W10 (FS)` | **Ha** |

- **Kritik yo'l (Critical Path):** `W1 → W2 → W4 → W5 → W6 → W8 → W9 → W10` = **25 kun**.
- **Resurs yuklamasi tekshiruvi:** Har bir ijrochi bir kunda faqat bitta vazifa bilan band (ortiqcha yuklama yo'q).

---

## 2. Risk registri (8 ta xatar, P×I bo'yicha saralangan)

| ID | Risk tavsifi | P | I | R = P×I | Daraja | Egasi | Javob chorasi (qisqacha) | Status |
|---|---|---|---|---|---|---|---|---|
| `R-01` | Backend ombor tranzaksiyasi va to'lov moduli kechikishi (`W5–W6`) | 4 | 5 | **20** | Kritik | Backend dasturchi | Har kuni progress tekshirish, 10-kundan parallel test API tayyorlash | Faol (Kuzatuvda) |
| `R-02` | Ehtiyot qism qoldig'i manfiyga tushib qolishi (sinxron xato) | 4 | 4 | **16** | Yuqori | Backend dasturchi | DB tranzaksiya (`ATOMIC`), `stock_qty >= qty` validatsiyasi va unit-test | Ochiq |
| `R-03` | Talablar kengayishi (`Scope creep`: mobil ilova / Click so'ralishi) | 3 | 5 | **15** | Yuqori | Juraqulov Bunyod | L1 Xartiyadagi `Out-of-Scope` ga tayanib MVP dan keyingi bosqichga o'tkazish | Nazoratda |
| `R-04` | Frontend va Backend API formatlari mos kelmasligi (`W8`) | 3 | 4 | **12** | O'rta-yuqori | Frontend + Backend | 5-kunda umumiy JSON/API shartnomasini tasdiqlash | Ochiq |
| `R-05` | Sinov ma'lumotlari yetishmasligi yoki test vaqti qisqarishi (`W9`) | 3 | 3 | **9** | O'rta | QA / Tester | Oldindan seed-skript (15 mijoz, 20 avto, 25 buyurtma) tayyorlash | Ochiq |
| `R-06` | Davlat raqami, VIN va o'lchov birligi format xatolari | 2 | 4 | **8** | O'rta | Frontend dasturchi | Forma maskalari va majburiy maydon validatsiyasini qo'shish | Ochiq |
| `R-07` | Git branchlarda merge conflict va o'zgarishlar yo'qolishi | 2 | 3 | **6** | Past-o'rta | Juraqulov Bunyod | Kichik PR lar, `main` dan tez-tez yangilanish olish va review | Nazoratda |
| `R-08` | Elektr yoki internet uzilishi sababli ish to'xtab qolishi | 1 | 4 | **4** | Past | Juraqulov Bunyod | Lokal Git commitlar va oflayn ishlash imkonini saqlash | Nazoratda |

---

## 3. Kechikish ssenariysi tahlili (`W5` Backend kechikishi)

- **2 kunlik kechikish (Mustaqil topshiriq 10):** `W5` 5 kun o'rniga 7 kun davom etsa (10–16-kunlar), kritik yo'ldagi `W6, W8, W9, W10` 2 kunga siljiydi va yakuniy sana `25-kun (03.01)` dan **`27-kun (05.01)`** ga suriladi.
- **3 kunlik kechikish (Amaliyot 9-qadam):** `W5` 8 kun davom etsa (10–17-kunlar), loyiha **`28-kun (06.01)`** da yakunlanadi.
- **Risk statusi o'zgarishi:** `R-01` statusi *«Faol (Kuzatuvda)»* dan **«Yuz berdi (Triggered)»** ga o'tadi (`P=5, I=5, R=25`); `W7` dagi 4 kunlik zaxira (slack) sababli Frontend kechikmaydi va `W8` integratsiyasi uchun mock-API bilan oldindan tayyorgarlik ko'riladi.
