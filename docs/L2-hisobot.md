# LABORATORIYA ISHI HISOBOTI

---

**O'zbekiston Respublikasi Oliy ta'lim, fan va innovatsiyalar vazirligi**  
**Abu Rayhon Beruniy nomidagi Urganch davlat universiteti**  

- **Fan:** Loyiha boshqaruvi  
- **Laboratoriya mashg'uloti:** L2 — User story yozish va baholash. Planning Poker bilan story point belgilash  
- **Loyiha mavzusi:** Avtoservis boshqaruv tizimi *(Avtomobillar, mijozlar, ta'mirlash ishlari, ehtiyot qismlar va to'lovlarni boshqarish)*  
- **Bajardi:** Juraqulov Bunyod  
- **Guruh:** 234-guruh  
- **Sana:** 09.12.2026  

---

## 1. Ishning maqsadi va foydalanilgan dasturiy vositalar

**Ishning maqsadi:**  
«Avtoservis boshqaruv tizimi» loyihasi bo'yicha foydalanuvchi ehtiyojlarini **User Story** shaklida rasmiylashtirish, har bir story uchun tekshiriladigan **Acceptance Criteria** (qabul qilish mezonlari) tuzish, story'larni **INVEST** tamoyillari asosida bo'laklash hamda **Planning Poker** usuli bilan jamoaviy nisbiy murakkablik (**Story Point**)ni baholab, ustuvorlik bo'yicha tartiblangan **Product Backlog** yaratish.

**Foydalanilgan dasturiy vositalar:**  
- GitHub Issues / elektron jadval (Backlog yuritish uchun)
- Planning Poker kartalari (`1, 2, 3, 5, 8, 13` Fibonachchi ketma-ketligi)
- Matn muharriri (VS Code) va Markdown / Word hujjat vositalari

---

## 2. Amaliy ish uchun boshlang'ich vaziyat

«Avtoservis boshqaruv tizimi»da asosiy jarayonlar: **Qabul menejeri (kassir)** mijoz va avtomobilni ro'yxatga olib ta'mirlash buyurtmasini ochadi hamda yakunda to'lov qabul qiladi; **Usta (mexanik)** buyurtmani bajarib statusini yangilaydi va sarflangan ehtiyot qismlarni kiritadi; **Omborchi** ehtiyot qismlar qoldig'ini nazorat qiladi; **Administrator** foydalanuvchi rollari va moliyaviy hisobotlarni boshqaradi.

---

## 3. Amaliyotni bajarish bosqichlari (1–8-qadamlar)

### 1-qadam. 3 ta asosiy rolni aniqlash
Loyiha doirasida foydalanuvchilar 3 ta asosiy rol guruhiga ajratildi:
1. **Qabul menejeri (Kassir)**
2. **Usta (Mexanik) / Omborchi**
3. **Administrator**

### 2–3-qadamlar. Backlog uchun 8 ta User Story va har biri uchun 3+ Acceptance Criteria
Backlog uchun `Men [rol] sifatida [amal]ni xohlayman, shunda [foyda]` shablonida **8 ta User Story** (`US-01`–`US-08`) va har biri uchun **3 tadan o'lchanadigan Acceptance Criteria** tuzildi (batafsil matn [`docs/product-backlog.md`](product-backlog.md) va quyidagi 4-bo'limda keltirilgan).

### 4-qadam. INVEST mezonlari bo'yicha tekshirish va katta story'larni bo'laklash
Barcha story'lar **INVEST** (*Independent, Negotiable, Valuable, Estimable, Small, Testable*) mezonlari asosida tekshirildi. Juda katta (Epic hajmidagi) 2 ta dastlabki story bitta sprintga sig'magani sababli mustaqil kichik story'larga ajratildi (4-bo'lim, 5-topshiriq).

### 5–7-qadamlar. Planning Poker bilan baholash (1, 2, 3, 5, 8, 13 kartalar)
4 nafar jamoa a'zosi (*1-a'zo: Juraqulov Bunyod, 2-a'zo: Backend dasturchi, 3-a'zo: Frontend dasturchi, 4-a'zo: QA/Tester*) bilan `1, 2, 3, 5, 8, 13` kartalaridan foydalanib Planning Poker o'tkazildi. Story mazmuni o'qilgach, barcha a'zolar bir vaqtda karta ochdi; eng yuqori va eng past baho berganlar sababini tushuntirdi va qayta ovoz berish orqali yakuniy **Story Point (SP)** belgilandi.

### 8-qadam. Yakuniy Backlog protokolini saqlash
Baholangan barcha 8 ta story ustuvorlik (`P1`, `P2`, `P3`), qiymat, Story Point va mas'ul bilan tartiblanib [`docs/product-backlog.md`](product-backlog.md) faylida saqlandi.

---

## 4. Mustaqil bajariladigan topshiriqlar (10 ta)

*(Uslubiy ko'rsatma izohiga ko'ra barcha 10 ta topshiriq tanlangan «Avtoservis boshqaruv tizimi» loyihasi asosida bajarildi: qo'llanmadagi namunaviy 3 ta rol — Talaba / O'qituvchi / Administrator o'rniga loyihamizning 3 ta asosiy roli — Qabul menejeri / Usta-Omborchi / Administrator olindi.)*

### 1-topshiriq. 1-rol (Qabul menejeri / Kassir) uchun 3 ta User Story
- **US-01:** *Men **Qabul menejeri** sifatida yangi mijoz va uning avtomobilini tizimga kiritishni xohlayman, shunda keyingi murojaatlarda ularning tarixini bir zumda topa olaman.*
- **US-02:** *Men **Qabul menejeri** sifatida avtomobil uchun ta'mirlash buyurtmasi (buyurtma-naryad) ochib ustaga biriktirishni xohlayman, shunda ish jarayoni rasmiy navbatga qo'yiladi.*
- **US-03:** *Men **Qabul menejeri** sifatida yakunlangan buyurtma bo'yicha to'lovni qayd etib chek chiqarishni xohlayman, shunda mijoz bilan hisob-kitob shaffof va xatosiz bo'ladi.*

### 2-topshiriq. 2-rol (Usta / Omborchi) uchun 3 ta User Story
- **US-04:** *Men **Usta (Mexanik)** sifatida o'zimga biriktirilgan buyurtmalarni ko'rib, bajarilish statusini yangilashni xohlayman, shunda menejer avtomobil holatini bilib turadi.*
- **US-05:** *Men **Usta** sifatida ta'mirlash buyurtmasiga sarflangan ehtiyot qismlarni biriktirishni xohlayman, shunda ombor qoldig'i va buyurtma narxi avtomatik yangilanadi.*
- **US-06:** *Men **Omborchi** sifatida ehtiyot qismlar kirimini kiritish va kam qolgan detallarni ko'rishni xohlayman, shunda ustaxona kerakli detalsiz qolib ketmaydi.*

### 3-topshiriq. 3-rol (Administrator) uchun 2 ta User Story
- **US-07:** *Men **Administrator** sifatida xodimlar akkauntini yaratish va ularga rol biriktirishni xohlayman, shunda har bir xodim faqat o'z vakolatiga mos bo'limlarga kira oladi.*
- **US-08:** *Men **Administrator** sifatida kunlik va oylik tushum hamda bajarilgan buyurtmalar hisobotini ko'rishni xohlayman, shunda avtoservis daromadini tahlil qila olaman.*

### 4-topshiriq. Har bir story uchun 3 tadan o'lchanadigan Acceptance Criteria

| ID | Story qisqacha mazmuni | Acceptance Criteria (3 tadan) |
|---|---|---|
| `US-01` | Mijoz va avtomobilni kiritish | 1) F.I.Sh. va `+998...` telefon formati tekshiriladi; 2) Davlat raqami unikal bo'ladi (takror kiritilsa xato chiqadi); 3) Saqlangach mijoz kartasida avtomobil ko'rinadi. |
| `US-02` | Buyurtma-naryad ochish | 1) Avtomobil, nosozlik va usta majburiy tanlanadi; 2) Yangi buyurtma avtomatik `"Kutilmoqda"` statusini oladi; 3) Tanlangan ustaning ro'yxatida darhol paydo bo'ladi. |
| `US-03` | To'lov qabul qilish va chek | 1) Jami summa (`ish haqi + detallar`) avtomatik hisoblanadi; 2) Naqd/karta/qisman to'lov saqlanib status yangilanadi; 3) Chop etishga tayyor chek shakllanadi. |
| `US-04` | Buyurtma statusini yangilash | 1) Usta faqat o'z buyurtmalarini ko'radi; 2) Status `Kutilmoqda → Jarayonda → Tayyor` tartibida o'tadi; 3) Har o'zgarishda vaqt belgisi saqlanadi. |
| `US-05` | Ehtiyot qism biriktirish | 1) Miqdor ombor qoldig'idan oshmasligi tekshiriladi; 2) Ombor qoldig'i tranzaksiya ichida kamayadi; 3) Buyurtma jami summasi avtomatik qayta hisoblanadi. |
| `US-06` | Ombor kirimi va nazorat | 1) Nomi, `SKU`, o'lchov birligi, narxi va `min_qty` saqlanadi; 2) `stock_qty <= min_qty` bo'lsa ogohlantirish chiqadi; 3) Kirimda qoldiq avtomatik ko'payadi. |
| `US-07` | Login va rollar boshqaruvi | 1) Parol xeshlangan holda saqlanadi; 2) 4 ta rol bo'yicha ruxsatlar cheklanadi; 3) Ruxsatsiz murojaatda `403 Forbidden` qaytariladi. |
| `US-08` | Moliyaviy hisobotlar | 1) Sana oralig'i (`dan — gacha`) filtri ishlaydi; 2) Buyurtma soni, naqd/karta tushumi va foyda ko'rinadi; 3) Natija CSV/bosma shaklga eksport qilinadi. |

### 5-topshiriq. 2 ta katta story'ni kichik mustaqil story'larga ajratish

| Katta (Epic) User Story | Muammo (INVEST) | Bo'laklangan kichik mustaqil story'lar |
|---|---|---|
| **Epic-1:** *Qabul menejeri sifatida mijozni ro'yxatga olish, buyurtma ochish va to'lovni yopishni bir oqimda bajarishni xohlayman.* | Juda katta (**Small** emas), bitta sprintda baholash va testlash qiyin | 1) `US-01`: Mijoz va avtomobilni ro'yxatga olish (3 SP)<br>2) `US-02`: Buyurtma-naryad ochish (3 SP)<br>3) `US-03`: To'lov qabul qilish va chek (5 SP) |
| **Epic-2:** *Usta va omborchi sifatida ta'mirlash jarayoni va ehtiyot qismlar omborini to'liq yuritishni xohlayman.* | Bir nechta rol aralashgan (**Independent** va **Small** buzilgan) | 1) `US-04`: Buyurtma statusini yangilash (2 SP)<br>2) `US-05`: Buyurtmaga detal biriktirish (8 SP)<br>3) `US-06`: Ombor kirimi va minimal qoldiq (5 SP) |

### 6-topshiriq. Stories jadvalida qiymat (Value) va murakkablik (Complexity) taqqoslanishi

| ID | User Story | Biznes qiymati | Texnik murakkablik | Nisbat (Qiymat / Murakkablik) |
|---|---|---|---|---|
| `US-04` | Buyurtma statusini yangilash | Yuqori | Past (`2 SP`) | Juda foydali («tez g'alaba») |
| `US-01` | Mijoz va avtomobil kiritish | Yuqori | Past-o'rta (`3 SP`) | Yuqori ustuvorlik |
| `US-02` | Buyurtma-naryad ochish | Yuqori | Past-o'rta (`3 SP`) | Yuqori ustuvorlik |
| `US-07` | Login va rollar boshqaruvi | Yuqori | Past-o'rta (`3 SP`) | Poydevor (asosiy xavfsizlik) |
| `US-03` | To'lov va chek chiqarish | Yuqori | O'rta (`5 SP`) | Muhim moliyaviy modul |
| `US-06` | Ombor kirimi va qoldiq nazorati | O'rta | O'rta (`5 SP`) | 2-navbatdagi muhim modul |
| `US-08` | Moliyaviy hisobotlar | O'rta | O'rta (`5 SP`) | MVP oxirida qo'shiladi |
| `US-05` | Detal biriktirish va avtomatik chiqim | Yuqori | Yuqori (`8 SP`) | Murakkab, lekin asosiy qiymat |

### 7–8-topshiriqlar. 4 kishi bilan Planning Poker (1- va 2-ovoz natijalari)

**Ishtirokchilar:** 1-a'zo (Bunyod — Loyiha rahbari), 2-a'zo (Backend dasturchi), 3-a'zo (Frontend dasturchi), 4-a'zo (QA/Tester).

| ID | Story nomi | 1-ovoz (4 kishi) | Farq bormi? | 2-ovoz (muhokamadan keyin) | Yakuniy SP |
|---|---|---|---|---|---|
| `US-01` | Mijoz va avtomobil kiritish | `3, 3, 2, 3` | Kichik farq | `3, 3, 3, 3` | **3 SP** |
| `US-02` | Buyurtma-naryad ochish | `3, 5, 3, 3` | Kichik farq | `3, 3, 3, 3` | **3 SP** |
| `US-03` | To'lov qabul qilish va chek | `3, 5, 8, 8` | O'rta farq | `5, 5, 5, 5` | **5 SP** |
| `US-04` | Buyurtma statusini yangilash | `2, 2, 3, 2` | Deyarli yo'q | `2, 2, 2, 2` | **2 SP** |
| `US-05` | Ehtiyot qism biriktirish va qoldiq | `3, 5, 8, 13` | **Keskin farq** | `8, 8, 8, 8` | **8 SP** |
| `US-06` | Ombor kirimi va minimal qoldiq | `3, 5, 5, 8` | O'rta farq | `5, 5, 5, 5` | **5 SP** |
| `US-07` | Login va rollar boshqaruvi | `2, 3, 3, 5` | Kichik farq | `3, 3, 3, 3` | **3 SP** |
| `US-08` | Kunlik/oylik moliyaviy hisobotlar | `2, 5, 8, 13` | **Keskin farq** | `5, 5, 5, 5` | **5 SP** |

### 9-topshiriq. Baholar keskin farq qilgan 2 ta story sababini izohlash
1. **`US-05` (1-ovoz: `3` vs `13` → Yakuniy: `8 SP`):** Frontend a'zosi buni oddiy ro'yxatdan detal tanlash deb o'ylab `3` ball qo'ygan, QA/Backend esa ikki ustaning bir vaqtda oxirgi detalni tanlab manfiy qoldiqqa tushirib qo'ymasligi uchun DB tranzaksiyasi, qoldiq tekshiruvi va jami narxni qayta hisoblash murakkabligini hisobga olib `13` qo'ygan. Muhokamadan so'ng jamoa **8 SP** ga kelishdi.
2. **`US-08` (1-ovoz: `2` vs `13` → Yakuniy: `5 SP`):** Loyiha rahbari oddiy jadval ko'rinishini nazarda tutib `2` ball bergan, QA esa murakkab PDF grafiklar va soliq hisobotlari ham kiradi deb o'ylab `13` bergan. Scope bo'yicha faqat kunlik/oylik tushum jadvali va CSV eksport ekanligi aniqlashtirilgach, barcha **5 SP** ga ovoz berdi.

### 10-topshiriq. Backlogni ustuvorlik bo'yicha tartiblash va umumiy SP ni hisoblash

| Tartib | Ustuvorlik | ID | Story nomi | Rol | SP | Mas'ul |
|---|---|---|---|---|---|---|
| 1 | P1 (Yuqori) | `US-07` | Login va rollar boshqaruvi | Administrator | 3 | Juraqulov Bunyod |
| 2 | P1 (Yuqori) | `US-01` | Mijoz va avtomobilni ro'yxatga olish | Qabul menejeri | 3 | Juraqulov Bunyod |
| 3 | P1 (Yuqori) | `US-02` | Buyurtma-naryad ochish | Qabul menejeri | 3 | Juraqulov Bunyod |
| 4 | P1 (Yuqori) | `US-04` | Buyurtma statusini yangilash | Usta | 2 | Juraqulov Bunyod |
| 5 | P1 (Yuqori) | `US-05` | Ehtiyot qism biriktirish va qoldiq kamayishi | Usta | 8 | Juraqulov Bunyod |
| 6 | P1 (Yuqori) | `US-03` | To'lov qabul qilish va chek chiqarish | Qabul menejeri | 5 | Juraqulov Bunyod |
| 7 | P2 (O'rta) | `US-06` | Ombor kirimi va minimal qoldiq nazorati | Omborchi | 5 | Juraqulov Bunyod |
| 8 | P3 (Past) | `US-08` | Kunlik/oylik moliyaviy hisobotlar | Administrator | 5 | Juraqulov Bunyod |

**Umumiy Story Point yig'indisi:** `3 + 3 + 3 + 2 + 8 + 5 + 5 + 5 =` **34 SP**.

---

## 5. Nazorat savollariga javoblar

**1. User story va task orasidagi farq nima?**  
**User story** — foydalanuvchi nuqtayi nazaridan biznes qiymatini ifodalaydi (*«kim, nima va nima uchun»* xohlashini ko'rsatadi). **Task** esa shu user story'ni amalga oshirish uchun dasturchilar bajaradigan aniq texnik ish qadamidir (masalan, *«DB jadvalini yaratish»*, *«POST /orders API yozish»*).

**2. Acceptance criteria qanday tekshiriladi?**  
Har bir acceptance criterion aniq, o'lchanadigan shart bo'lgani uchun u funksional testlar (qo'lda sinov ssenariylari yoki avtomatlashtirilgan unit/integration testlar) orqali tekshiriladi. Agar barcha mezonlar «O'tdi (Pass)» bo'lsa, story bajarilgan (Done) deb qabul qilinadi.

**3. Story pointni nega soat deb qabul qilmaymiz?**  
Chunki soat har bir dasturchining tajribasiga qarab o'zgaradi (tajribali dasturchi 2 soatda, yangi dasturchi 6 soatda qiladi). **Story point** esa vaqtni emas, balki vazifaning **nisbiy hajmi, murakkabligi va noaniqligi**ni o'lchaydi — shu bois butun jamoa uchun barqaror o'lchov bo'lib qoladi.

**4. Planning Poker’da baholar farqi nimadan kelib chiqadi?**  
Baholar farqi jamoa a'zolarining texnik tajribasi turlichaligidan, yashirin chetki holatlarni (edge case'lar, xavfsizlik, tranzaksiya) turlicha ko'rishidan hamda talablar (scope) haqidagi tushunmovchiliklardan kelib chiqadi.

**5. INVEST mezonlaridan ikkitasi uchun misol keltiring.**  
- **Small (Kichik):** *«Butun avtoservis tizimini yaratish»* o'rniga *«Usta sifatida buyurtma statusini yangilash (`US-04`, 2 SP)»* kabi bitta sprintga sig'adigan kichik story yozish.
- **Testable (Tekshiriladigan):** *«Tizim qulay bo'lishi kerak»* deyish o'rniga *«Davlat raqami takror kiritilganda tizim xato xabarini chiqaradi va saqlashga yo'l qo'ymaydi»* tarzida aniq tekshirish shartini yozish.

---

## 6. Xulosa

Ushbu L2 laboratoriya mashg'ulotida «Avtoservis boshqaruv tizimi» loyihasi uchun 3 ta asosiy rol bo'yicha 8 ta User Story, ularning 24 ta o'lchanadigan Acceptance Criteria shartlari hamda Planning Poker asosida baholangan 34 SP hajmdagi tartiblangan Product Backlog yaratildi. Ish jarayonida dastlabki talablarning haddan tashqari yirikligi va jamoa a'zolari o'rtasida murakkablik bo'yicha turlicha talqin (`US-05` va `US-08`) muammosi yuzaga keldi; bu muammo yirik story'larni INVEST mezonlari asosida bo'laklash va Planning Poker muhokamasida aniq Scope chegarasini kelishib olish orqali bartaraf etildi.
