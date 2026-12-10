# LABORATORIYA ISHI HISOBOTI

---

**O'zbekiston Respublikasi Oliy ta'lim, fan va innovatsiyalar vazirligi**  
**Abu Rayhon Beruniy nomidagi Urganch davlat universiteti**  

- **Fan:** Loyiha boshqaruvi  
- **Laboratoriya mashg'uloti:** L4 — Gantt diagrammasini qurish. Risk registrini tuzish  
- **Loyiha mavzusi:** Avtoservis boshqaruv tizimi *(Avtomobillar, mijozlar, ta'mirlash ishlari, ehtiyot qismlar va to'lovlarni boshqarish)*  
- **Bajardi:** Juraqulov Bunyod  
- **Guruh:** 234-guruh  
- **Sana:** 10.12.2026  

---

## 1. Ishning maqsadi va foydalanilgan dasturiy vositalar

**Ishning maqsadi:**  
«Avtoservis boshqaruv tizimi» loyihasining barcha vazifalarini **WBS** tarzida tarkiblash, muddat, mas'ul va **dependency** (`FS`) bog'liqliklari asosida **Gantt diagrammasi**ni qurish, **kritik yo'l (Critical Path)** va resurs yuklamasini tekshirish hamda **Risk registri**ni (`P`, `I`, `R = P × I`) tuzib, kechikish ssenariysini modellashtirish.

**Foydalanilgan dasturiy vositalar:**  
- Gantt diagrammasi generatori va elektron jadval (`docs/gantt-chart.png`)
- Markdown va Word (`.docx`) hujjat vositalari
- Git va GitHub (`palatakadastr58-crypto/avtoservis-boshqaruv-tizimi`)

---

## 2. Amaliy ish uchun boshlang'ich vaziyat

4 hafta (25 ish kuni) ichida **«Avtoservis boshqaruv tizimi» MVP** veb-ilovasini ishlab chiqish rejalashtirilgan: talablar va hujjatlar (`3 kun`), ma'lumotlar bazasi (`2 kun`), UI/UX va Frontend (`10 kun`), Backend API (`12 kun`), integratsiya (`3 kun`), testlash va yakuniy namoyish (`5 kun`).

---

## 3. Amaliyotni bajarish bosqichlari (1–9-qadamlar)

1. **WBS tuzish:** Loyiha ishlari 10 ta aniq vazifaga (`W1`–`W10`) ajratildi (`docs/gantt-and-risks.md`).
2. **Muddat va mas'ul:** Har bir vazifa uchun boshlanish/tugash kunlari (`1–25-kun`, `10.12.2026–03.01.2027`), davomiyligi va mas'ul ijrochi belgilandi.
3. **Bog'liqliklar (`Dependency`):** `W2` va `W3` ishlari `W1` (talablar) tugagach (`FS`) boshlanadi; `W8` integratsiyasi `W6` (Backend) va `W7` (Frontend) ikkalasiga bog'liq (`FS`).
4. **Gantt diagrammasi va Milestone:** Jadval asosida visual Gantt diagrammasi ([`docs/gantt-chart.png`](gantt-chart.png)) chizildi, 2 ta nazorat nuqtasi (`M1` va `M2`) belgilandi.
5. **Resurs yuklamasi tekshiruvi:** Backend dasturchi (`W2→W4→W5→W6→W8`), Frontend/UI (`W3→W7→W8`), QA (`W9`) va PM (`W1, W10`) vazifalari ketma-ket joylashtirildi — bir kunda hech bir ijrochi ikkita ishda band emas.
6. **Risk registri:** 8 ta asosiy loyiha xatari (`R-01`–`R-08`) yozildi.
7. **Baholash:** Ehtimol (`P`: 1–5) va ta'sir (`I`: 1–5) baholanib, `R = P × I` hisoblandi hamda kamayish tartibida saralandi.
8. **Eng yuqori 3 risk:** `R-01` (`20`), `R-02` (`16`) va `R-03` (`15`) uchun oldini olish, javob rejasi, mas'ul va trigger belgilandi.
9. **Kechikish ssenariysi:** Backend (`W5`) 2 kun kechiksa loyiha muddati **27-kungacha**, 3 kun kechiksa **28-kungacha** surilishi hisoblab chiqildi va `R-01` statusi qayta baholandi.

---

## 4. Mustaqil bajariladigan topshiriqlar (10 ta)

### 1–2-topshiriqlar. 10 vazifali WBS, mas'ul, davomiylik va muddat

| Kod | WBS vazifasi | Mas'ul | Davomiylik | Boshlanish | Tugash | Bog'liqlik |
|---|---|---|---|---|---|---|
| `W1` | Talablarni yig'ish, Xartiya va TZ tuzish | Juraqulov Bunyod (PM) | 3 kun | 1-kun (10.12) | 3-kun (12.12) | — |
| `W2` | Ma'lumotlar bazasi (ER-sxema) loyihalash | Backend dasturchi | 2 kun | 4-kun (13.12) | 5-kun (14.12) | `W1 (FS)` |
| `W3` | UI/UX sahifalar maketini chizish | Frontend / UI | 5 kun | 4-kun (13.12) | 8-kun (17.12) | `W1 (FS)` |
| `W4` | Backend: Login, Mijozlar va Avtomobillar API | Backend dasturchi | 4 kun | 6-kun (15.12) | 9-kun (18.12) | `W2 (FS)` |
| `W5` | Backend: Buyurtma-naryad va Ombor tranzaksiyasi | Backend dasturchi | 5 kun | 10-kun (19.12) | 14-kun (23.12) | `W4 (FS)` |
| `W6` | Backend: To'lovlar, chek va hisobot moduli | Backend dasturchi | 3 kun | 15-kun (24.12) | 17-kun (26.12) | `W5 (FS)` |
| `W7` | Frontend sahifalarni yaratish (HTML/CSS/JS) | Frontend / UI | 5 kun | 9-kun (18.12) | 13-kun (22.12) | `W3 (FS)` |
| `W8` | Frontend va Backend integratsiyasi | Backend + Frontend | 3 kun | 18-kun (27.12) | 20-kun (29.12) | `W6 (FS), W7 (FS)` |
| `W9` | Tizimni testlash (15 mijoz, 20 avto, 25 buyurtma) | QA / Tester | 3 kun | 21-kun (30.12) | 23-kun (01.01) | `W8 (FS)` |
| `W10` | Xatolarni tuzatish, hujjatlar va yakuniy Demo | Juraqulov Bunyod (PM) | 2 kun | 24-kun (02.01) | 25-kun (03.01) | `W9 (FS)` |

### 3-topshiriq. 3 ta vazifa orasidagi Dependency ko'rsatkichi
1. `W1 → W2 (FS)` va `W1 → W3 (FS)`: Talablar va TZ tasdiqlanmasdan (`W1`) DB sxemasi (`W2`) hamda UI maketlari (`W3`) boshlanmaydi.
2. `W6, W7 → W8 (FS)`: Frontend-Backend integratsiyasi (`W8`) ham Backend to'lov API (`W6`), ham Frontend sahifalari (`W7`) tayyor bo'lgandan keyingina boshlanadi.
3. `W8 → W9 (FS)`: Tizimni yakuniy testlash (`W9`) integratsiya (`W8`) tugagach boshlanadi.

### 4–5-topshiriqlar. Gantt diagrammasi va 2 ta Milestone
- **Milestone 1 (`M1`):** 3-kun (`12.12.2026`) — *Talablar, Xartiya va TZ tasdiqlandi* (`W1` tugashi).
- **Milestone 2 (`M2`):** 25-kun (`03.01.2027`) — *MVP yakuniy topshirildi (Deadline)* (`W10` tugashi).
- Gantt diagrammasi tasviri: [`docs/gantt-chart.png`](gantt-chart.png).

![Gantt diagrammasi](gantt-chart.png)

### 6-topshiriq. Kritik yo'lni aniqlash va izohlash
Loyihadagi ikki asosiy yo'l davomiyligi:
- **UI/Frontend tarmog'i:** `W1 (3) + W3 (5) + W7 (5) = 13 kun` (13-kuni tugaydi, `W8` 18-kuni boshlangani uchun **4 kun bo'sh zaxira / slack** mavjud).
- **Backend tarmog'i (Kritik yo'l):** `W1 (3) + W2 (2) + W4 (4) + W5 (5) + W6 (3) + W8 (3) + W9 (3) + W10 (2) =` **25 kun**.

**Xulosa:** Eng uzun zanjir — `W1 → W2 → W4 → W5 → W6 → W8 → W9 → W10` (**25 kun**) loyihaning **Kritik yo'li**dir. Ushbu zanjirdagi har qanday kechikish yakuniy topshirish sanasini to'g'ridan-to'g'ri suradi.

### 7–8-topshiriqlar. 8 ta riskdan iborat Risk registri (`P`, `I`, `P×I` bo'yicha saralangan)

| ID | Risk tavsifi | P | I | P×I | Egasi | Status |
|---|---|---|---|---|---|---|
| `R-01` | Backend ombor tranzaksiyasi va to'lov moduli kechikishi (`W5–W6`) | 4 | 5 | **20** | Backend dasturchi | Faol |
| `R-02` | Ehtiyot qism qoldig'i manfiyga tushib qolishi (sinxron xato) | 4 | 4 | **16** | Backend dasturchi | Ochiq |
| `R-03` | Talablar kengayishi (`Scope creep`: mobil ilova / Click so'ralishi) | 3 | 5 | **15** | Juraqulov Bunyod | Nazoratda |
| `R-04` | Frontend va Backend API formatlari mos kelmasligi (`W8`) | 3 | 4 | **12** | Frontend + Backend | Ochiq |
| `R-05` | Sinov ma'lumotlari yetishmasligi yoki test vaqti qisqarishi (`W9`) | 3 | 3 | **9** | QA / Tester | Ochiq |
| `R-06` | Davlat raqami, VIN va o'lchov birligi format xatolari | 2 | 4 | **8** | Frontend dasturchi | Ochiq |
| `R-07` | Git branchlarda merge conflict va o'zgarishlar yo'qolishi | 2 | 3 | **6** | Juraqulov Bunyod | Nazoratda |
| `R-08` | Elektr yoki internet uzilishi sababli ish to'xtab qolishi | 1 | 4 | **4** | Juraqulov Bunyod | Nazoratda |

### 9-topshiriq. Eng katta 3 risk uchun javob strategiyasi

| ID | Strategiya turi | Oldini olish (Mitigation) | Javob rejasi (Contingency) | Mas'ul | Trigger (Belgi) |
|---|---|---|---|---|---|
| `R-01` (`20`) | Kamaytirish (`Mitigate`) | 10-kundan `W5` ni kunlik tekshirish, test JSON API tayyorlash | `W7` dagi 4 kun zaxirada Frontendni mock-API bilan tayyorlab, `W8` va `W10` da vaqtni qisqartirish | Backend dasturchi | 12-kunda `W5` ning 50% qismi tayyor emas |
| `R-02` (`16`) | Oldini olish (`Avoid`) | DB darajasida `ATOMIC` tranzaksiya va `stock_qty >= qty` tekshiruvi yozish | Manfiy qoldiq aniqlansa operatsiyani `Rollback` qilib ogohlantirish chiqarish | Backend dasturchi | Test paytida qoldiq `0` dan pastga tushsa |
| `R-03` (`15`) | O'tkazib yuborish / Cheklash | L1 Xartiyadagi `Out-of-Scope` chegarasiga qat'iy amal qilish | Yangi talablarni 2-bosqich (MVP dan keyingi) backlogga olish | Juraqulov Bunyod | Buyurtmachi MVP ga kirmagan funksiya so'rasa |

### 10-topshiriq. 2 kunlik kechikish ssenariysida Gantt va risklar jadvalini yangilash
Faraz qilaylik, kritik yo'ldagi **`W5` (Buyurtma va ombor tranzaksiyasi)** kutilgan 5 kun o'rniga **2 kun kechikib (7 kun)** yakunlandi (3 kunlik kechikishda esa `28-kun` bo'ladi):
- **Gantt o'zgarishi:** `W5` tugashi `14-kun` → **`16-kun`** ga suriladi; `W6` (`17–19-kun`), `W8` (`20–22-kun`), `W9` (`23–25-kun`), `W10` (`26–27-kun`) ga siljiydi. Natijada **`M2` (Deadline)** `25-kundan` **`27-kungacha (+2 kun)`** ko'chadi. (Frontend `W7` 13-kuni tugab bo'lgani uchun kechikishga ta'sir qilmaydi.)
- **Risk jadvali yangilanishi:** `R-01` statusi *«Faol»* dan **«Yuz berdi (Triggered)»** ga o'tadi (`P=5, I=5, R=25`); `W8` integratsiya va `W10` tuzatish bosqichlari birlashtirilib (parallel testlash orqali) kechikishni 1 kunga qisqartirish chorasi ko'riladi.

---

## 5. Nazorat savollariga javoblar

**1. Gantt diagrammasining cheklovlari qanday?**  
Gantt diagrammasi vazifalarning texnik murakkabligini emas, faqat vaqt davomiyligini ko'rsatadi; katta loyihalarda o'qilishi qiyinlashadi va talablar tez o'zgaradigan Agile muhitida tez-tez qo'lda yangilashni talab qiladi.

**2. Dependency va milestone farqi nimada?**  
**Dependency** — ikki vazifa o'rtasidagi mantiqiy bog'liqlik (masalan, `FS` — birinchi ish tugagach ikkinchisi boshlanishi). **Milestone** esa davomiyligi `0 kun` bo'lgan muhim nazorat nuqtasi yoki yakuniy bosqich belgisidir (`M1`, `M2`).

**3. Kritik yo'l deganda nima tushuniladi?**  
**Kritik yo'l (Critical Path)** — loyihaning boshidan oxirigacha bo'lgan eng uzun bog'liq vazifalar zanjiri bo'lib, loyihaning eng qisqa yakunlanish muddatini belgilaydi; undagi har qanday kechikish yakuniy muddatni kechiktiradi.

**4. Risk va muammo bir xilmi?**  
Yo'q. **Risk** — kelajakda yuz berishi mumkin bo'lgan ehtimoliy hodisa (hali sodir bo'lmagan). **Muammo (Issue)** esa hozirning o'zida sodir bo'lib bo'lgan va zudlik bilan yechim talab qiladigan holatdir.

**5. `P×I` balli nimaga yordam beradi?**  
`R = P × I` (Ehtimol × Ta'sir) balli barcha risklarni miqdoriy baholab, eng xavfli va ustuvor risklarni (masalan, `R=20` va `R=16`) ajratib olishga hamda resurslarni avvalo o'shalarning oldini olishga yo'naltirishga yordam beradi.

---

## 6. Xulosa

Ushbu L4 laboratoriya mashg'ulotida «Avtoservis boshqaruv tizimi» loyihasi uchun 10 vazifali **WBS**, 2 ta milestone va bog'liqliklarga ega **Gantt diagrammasi** (`docs/gantt-chart.png`) hamda 8 ta xatardan iborat **Risk registri** ishlab chiqildi. Amaliyot davomida `W5` (ehtiyot qismlar tranzaksiyasi) kritik yo'lda joylashgani sababli 2 kunlik kechikish loyiha muddatini 25 kundan 27 kungacha surishi aniqlanib, `R-01` riski uchun parallel mock-API va oldindan unit-test yozish chorasi belgilandi.
