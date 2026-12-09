# LABORATORIYA ISHI HISOBOTI

---

**O'zbekiston Respublikasi Oliy ta'lim, fan va innovatsiyalar vazirligi**  
**Abu Rayhon Beruniy nomidagi Urganch davlat universiteti**  

- **Fan:** Loyiha boshqaruvi  
- **Laboratoriya mashg'uloti:** L1 — Loyiha xartiyasini tuzish. GitHub repozitoriyasi yaratish va sozlash  
- **Loyiha mavzusi:** Avtoservis boshqaruv tizimi *(Avtomobillar, mijozlar, ta'mirlash ishlari, ehtiyot qismlar va to'lovlarni boshqarish)*  
- **Bajardi:** Juraqulov Bunyod  
- **Guruh:** 234-guruh  
- **Sana:** 09.12.2026  

---

## 1. Ishning maqsadi va foydalanilgan dasturiy vositalar

**Ishning maqsadi:**  
Tanlangan "Avtoservis boshqaruv tizimi" loyihasi uchun loyiha maqsadi, qamrov chegarasi (Scope / Out-of-Scope), manfaatdor tomonlar (Stakeholders), o'lchanadigan muvaffaqiyat mezonlari (KPI) va 4 haftalik bosqichlarni belgilovchi **Loyiha xartiyasi (Project Charter)**ni tuzish hamda loyihani **Git/GitHub** yordamida versiyalash va hamkorlik uchun tayyorlash.

**Foydalanilgan dasturiy vositalar:**  
- Veb-brauzer (GitHub platformasi bilan ishlash uchun)
- Git (`git version 2.56.1.windows.1`)
- Matn muharriri (VS Code)
- Markdown formati (`.md` hujjatlar uchun)

---

## 2. Amaliy ish uchun boshlang'ich vaziyat

**"Avtoservis boshqaruv tizimi"** veb-tizimi avtoservis ustaxonalarida avtomobillar, mijozlar, ta'mirlash ishlari (buyurtma-naryadlar), ehtiyot qismlar ombori va to'lovlarni yagona platformada boshqarish uchun mo'ljallangan:
- **Qabul menejeri (kassir)** mijoz va avtomobilni ro'yxatga oladi, ta'mirlash buyurtmasini ochadi va to'lovni qabul qiladi;
- **Usta (mexanik)** o'ziga biriktirilgan ta'mirlash ishlarini bajaradi va holatini yangilaydi;
- **Omborchi** ehtiyot qismlar kirimi, chiqimi va qoldig'ini nazorat qiladi;
- **Administrator** xodimlar, narxnoma va umumiy moliyaviy hisobotlarni boshqaradi.

---

## 3. Amaliyotni bajarish bosqichlari

### 1-qadam. Loyiha nomi va muammosi
- **Loyiha nomi:** Avtoservis boshqaruv tizimi (`avtoservis-boshqaruv-tizimi`)
- **Muammo bayonoti:** Hozirda avtoservisda mijozlar ro'yxati, avtomobil ta'miri tarixi, ehtiyot qismlar sarfi va to'lovlar qog'oz daftarlar hamda tarqoq jadvallarda yuritilgani sababli ma'lumotlarni tezkor izlash, ombor qoldig'ini aniq bilish va moliyaviy nazoratni yuritish qiyin.

### 2-qadam. Loyiha xartiyasi jadvali

| Xartiya bandi | Mazmuni |
|---|---|
| **Maqsad** | Avtomobillar, mijozlar, ta'mirlash ishlari, ehtiyot qismlar va to'lovlar boshqaruvini yagona veb-tizimda markazlashtirish |
| **Asosiy natija** | 4 hafta ichida asosiy rollar uchun ishlaydigan MVP veb-ilova, `README.md`, `docs/project-charter.md` va GitHub repozitoriy |
| **Foydalanuvchilar** | Administrator, Qabul menejeri (kassir), Usta (mexanik), Omborchi, Mijoz |
| **Muddat** | 4 hafta |
| **Resurslar** | 1 ta ishlab chiquvchi (Juraqulov Bunyod), VS Code, Git, GitHub, brauzer |
| **Xatarlar** | Talablarning o'zgarishi, ehtiyot qismlar narxi va o'lchov birligidagi xatoliklar, vaqt tanqisligi |
| **Mas'ul** | Loyiha rahbari — Juraqulov Bunyod (234-guruh) |

### 3-qadam. Qamrov chegarasi (Scope va Out-of-Scope)
- **Qamrovga kiradi (In-Scope):** Login va rollarga ajratish; mijozlar bazasi; avtomobillar hisobi (davlat raqami, VIN, rusumi); ta'mirlash buyurtmalari va status kuzatuvi; ehtiyot qismlar ombori; to'lovlarni qayd etish (naqd/karta) va chek chiqarish.
- **Qamrovga kirmaydi (Out-of-Scope):** Android/iOS mobil ilova; Click/Payme onlayn to'lov tizimlari bilan integratsiya; soliq organlari (OFD/E-faktura) bilan avtomatik almashinuv; GPS/OBD-II qurilmalarga ulanish.

### 4-qadam. 4 haftalik taxminiy bosqichlar
1. **1-hafta (Talablar va rejalashtirish):** Muammoni tahlil qilish, xartiya tuzish, GitHub repozitoriy va Issues yaratish.
2. **2-hafta (Interfeys va Ma'lumotlar bazasi):** Mijoz, Avtomobil, Ta'mirlash, Ehtiyot qism va To'lov jadvallari sxemasini hamda UI maketlarni yaratish.
3. **3-hafta (Backend va biznes-mantiq):** Login, CRUD amallari, ombor qoldig'ini avtomatik kamaytirish va to'lov hisoblash qismini yozish.
4. **4-hafta (Testlash va namoyish):** Sinov ma'lumotlari bilan tekshirish, xatolarni tuzatish va yakuniy MVP namoyishi.

### 5–7-qadamlar. Git repozitoriyasi yaratish, fayllar va commitlar
Lokal kompyuterda `avtoservis-boshqaruv-tizimi` papkasida `README.md`, `.gitignore` va `docs/project-charter.md` fayllari yaratildi hamda Git orqali versiyalandi:

```bash
git init -b main
git add README.md .gitignore
git commit -m "Add README.md and .gitignore for AutoService project"
git add docs/project-charter.md
git commit -m "Add project charter in docs/project-charter.md"
```

GitHub bilan bog'lash va masofaviy serverga yuklash buyruqlari:
```bash
git remote add origin https://github.com/palatakadastr58-crypto/avtoservis-boshqaruv-tizimi.git
git push -u origin main
```
Repozitoriy manzili: https://github.com/palatakadastr58-crypto/avtoservis-boshqaruv-tizimi

### 8-qadam. GitHub Issues va Labellar
GitHub Issues bo'limida loyiha vazifalari uchun 2 ta label (`feature`, `documentation`) va 5 ta vazifa (Issue) tayyorlandi (batafsil ro'yxat 4-bo'limning 9-topshirig'ida keltirilgan).

> *Eslatma (Hisobotni topshirishda):* GitHub'ga `push` qilganingizdan so'ng quyidagi joylarga brauzerdan olingan skrinshotlarni joylashtiring:  
> - `[Skrinshot 1: GitHub repozitoriyasining asosiy sahifasi va README.md]`  
> - `[Skrinshot 2: GitHub Issues va Labellar ro'yxati]`  
> - `[Skrinshot 3: GitHub Commits (o'zgarishlar tarixi) sahifasi]`

---

## 4. Mustaqil bajariladigan topshiriqlar (10 ta)

*(Uslubiy ko'rsatma izohiga muvofiq asosiy topshiriqlar "Avtoservis boshqaruv tizimi" loyihasi asosida ketma-ket bajarildi; shuningdek 1–2-bandlarda ko'rsatilgan namunaviy mavzular bo'yicha ham qisqa yechimlar ilova qilindi.)*

### 1-topshiriq. "Kutubxona kitoblarini bron qilish" loyihasiga xartiya tuzish
| Parametr | "Kutubxona kitoblarini bron qilish" loyihasi |
|---|---|
| **Maqsad** | Talabalar tomonidan kutubxona kitoblarini onlayn izlash va oldindan bron qilish jarayonini raqamlashtirish |
| **Asosiy natija** | 4 hafta ichida kitob katalogi, qidiruv va bron qilish moduli ishlaydigan MVP veb-tizim |
| **Foydalanuvchilar** | Talaba (kitobxon), Kutubxonachi, Administrator |
| **Muddat va Resurs** | 4 hafta; 1–2 dasturchi, GitHub, VS Code, brauzer |
| **Xatar va Mas'ul** | Xatar: bir kitobga bir vaqtda ikki talaba bron qilishi; Mas'ul: loyiha rahbari |

### 2-topshiriq. "Talabalar davomatini qayd etish" loyihasining Scope va Out-of-Scope qismlari
- **Scope (Qamrovga kiradi):** O'qituvchi va talaba login sahifasi; guruhlar va fanlar ro'yxati; dars mashg'uloti bo'yicha "Keldi / Kelmadi / Sababli" belgilash; talaba va guruh kesimida oylik davomat hisoboti.
- **Out-of-Scope (Qamrovga kirmaydi):** Face-ID / biometrik kamera integratsiyasi; turniket apparatlari bilan bog'lanish; ota-onalarga avtomatik SMS-xabarnoma yuborish; mobil ilova.

### 3-topshiriq. "Avtoservis boshqaruv tizimi" loyihasining 5+ ta Stakeholder va ularning manfaati

| № | Stakeholder (Manfaatdor tomon) | Roli | Loyihadagi manfaati |
|---|---|---|---|
| 1 | **Avtoservis direktori / egasi** | Buyurtmachi | Ustaxona daromadi, xarajatlari va xodimlar samaradorligini real vaqtda ko'rish |
| 2 | **Qabul menejeri / Kassir** | Asosiy foydalanuvchi | Mijoz va avtomobilni tez ro'yxatga olish, buyurtma ochish va xatosiz to'lov qabul qilish |
| 3 | **Avtomexanik / Usta** | Foydalanuvchi | O'ziga biriktirilgan ta'mirlash ishlarini aniq ko'rish, sarflangan detallarni qayd etish |
| 4 | **Omborchi** | Foydalanuvchi | Ehtiyot qismlar kirimi/chiqimi va minimal qoldiq tugashini nazorat qilish |
| 5 | **Mijoz (Avtomobil egasi)** | Tashqi manfaatdor | Mashinaning ta'mirlash holatini, shaffof narxini va xizmat tarixini bilish |
| 6 | **Juraqulov Bunyod (Dasturchi)** | Loyiha rahbari | Loyihani belgilangan muddatda sifatli MVP darajasida topshirish |

### 4-topshiriq. Loyiha uchun 4 ta o'lchanadigan muvaffaqiyat mezoni (KPI)
1. 4 hafta yakunida 4 ta asosiy rol (Administrator, Qabul menejeri, Usta, Omborchi) uchun barcha CRUD amallari ishlaydigan MVP ishga tushiriladi.
2. Sinov bosqichida kamida 15 ta mijoz, 20 ta avtomobil va 25 ta ta'mirlash buyurtmasi xatosiz qayta ishlanadi.
3. Yangi mijoz va ta'mirlash buyurtmasini ro'yxatga olish vaqti 2 daqiqadan oshmaydi.
4. Ehtiyot qismlar qoldig'i kamayishi va yakuniy to'lov summasi 100% aniqlikda avtomatik hisoblanadi.

### 5-topshiriq. GitHub'da mavzu bo'yicha alohida repozitoriy yaratish
GitHub'da `avtoservis-boshqaruv-tizimi` nomli yangi repozitoriy yaratish tartibi:
- `New repository` → Repository name: `avtoservis-boshqaruv-tizimi` → Description: *"Avtomobillar, mijozlar, ta'mirlash ishlari, ehtiyot qismlar va to'lovlarni boshqarish tizimi"* → `Public` (yoki `Private`) → `Create repository`.
- Lokal repozitoriy bilan bog'lash: `git remote add origin https://github.com/palatakadastr58-crypto/avtoservis-boshqaruv-tizimi.git`.
- Repozitoriy havolasi: https://github.com/palatakadastr58-crypto/avtoservis-boshqaruv-tizimi

### 6-topshiriq. `README.md` fayli tarkibi
Loyiha ildizidagi [`README.md`](../README.md) fayliga quyidagi majburiy bo'limlar kiritildi:
- **Maqsad:** Avtoservis jarayonlarini avtomatlashtirish va 5 ta asosiy modul tavsifi;
- **O'rnatish:** `git clone`, `.env` sozlash va loyihani ishga tushirish bosqichlari;
- **Foydalanish:** Administrator, Qabul menejeri, Usta va Omborchi rollarining vazifalari;
- **Jamoa:** Juraqulov Bunyod, 234-guruh, Abu Rayhon Beruniy nomidagi Urganch davlat universiteti.

### 7-topshiriq. `docs/project-charter.md` yaratish va push qilish
Loyiha xartiyasi [`docs/project-charter.md`](project-charter.md) faylida yaratildi, `git add docs/project-charter.md` va `git commit` orqali tarixga yozildi.

### 8-topshiriq. `.gitignore` fayli
Loyiha ildizidagi [`.gitignore`](../.gitignore) faylida vaqtinchalik fayllar (`*.tmp`, `*.log`, `*.bak`, `.DS_Store`, `Thumbs.db`), muhit va maxfiy kalitlar (`.env`, `.env.local`, `*.key`, `*.pem`, `secrets/`), shuningdek IDE va kesh papkalari (`.vscode/`, `.idea/`, `__pycache__/`, `node_modules/`, `*.db`) Git kuzatuvidan chiqarildi.

### 9-topshiriq. GitHub'da 5 ta Issue va 2 ta label yaratish
Rejalashtirilgan labellar: `feature` (yangi funksionallik), `documentation` (hujjatlashtirish).  
5 ta Issue:
1. `[Auth] Login sahifasi va foydalanuvchi rollarini sozlash` (`feature`)
2. `[Mijoz/Avto] Mijozlar va avtomobillar bazasini yaratish` (`feature`)
3. `[Ta'mirlash] Ta'mirlash buyurtmalari (buyurtma-naryad) modulini yaratish` (`feature`)
4. `[Ombor] Ehtiyot qismlar hisobi va qoldiq nazorati` (`feature`)
5. `[Moliya] To'lovlarni qayd etish, chek va hujjatlashtirish` (`feature`, `documentation`)

### 10-topshiriq. Kamida 3 ta mazmunli commit bilan o'zgarishlar tarixi
Lokal repozitoriyda 3 ta alohida mazmunli commit amalga oshirildi:
1. `Add README.md and .gitignore for AutoService project` — loyiha tavsifi va maxfiy/vaqtinchalik fayllar filtrini qo'shish;
2. `Add project charter in docs/project-charter.md` — to'liq loyiha xartiyasi hujjatini qo'shish;
3. `Add L1 laboratory report and answers in docs/L1-hisobot.md` — laboratoriya hisoboti, mustaqil topshiriqlar va nazorat savollari javoblarini qo'shish.

---

## 5. Nazorat savollariga javoblar

**1. Xartiya bilan texnik topshiriqning farqi nimada?**  
Loyiha xartiyasi (Project Charter) — bu loyihaning umumiy g'oyasi, maqsadi, qamrov chegarasi, muddati, resurslari va manfaatdor tomonlarini qisqa hamda biznes tilida rasmiylashtiruvchi boshlang'ich hujjatdir. Texnik topshiriq (TZ / Technical Specification) esa dasturiy tizimning aniq texnik arxitekturasi, ma'lumotlar bazasi sxemasi, API, interfeys talablari va funksional/nofunksional spetsifikatsiyalarini batafsil belgilaydi.

**2. Scope chegarasi nima uchun zarur?**  
Scope (qamrov) chegarasi loyihaga nimalar kirishi (In-Scope) va nimalar kirmasligini (Out-of-Scope) aniq ajratib beradi. Bu loyiha davomida nazoratsiz kengayishning (scope creep) oldini oladi, muddat va resurslardan chiqib ketmaslikka hamda MVP ni o'z vaqtida topshirishga yordam beradi.

**3. Git `commit` va `push` orasida qanday farq bor?**  
`git commit` tayyorlangan o'zgarishlarni foydalanuvchining **lokal** kompyuteridagi Git repozitoriyasi tarixiga saqlaydi. `git push` esa lokal repozitariyda saqlangan ushbu commitlarni **masofaviy** serverga (masalan, GitHub'ga) yuklaydi.

**4. `README` va `.gitignore` qanday vazifa bajaradi?**  
`README.md` — repozitoriyning "tashrif qog'ozi" bo'lib, loyihaning maqsadi, o'rnatish tartibi, foydalanish qo'llanmasi va mualliflari haqida ma'lumot beradi. `.gitignore` esa maxfiy kalitlar (`.env`, `*.key`), vaqtinchalik fayllar (`*.log`, `*.tmp`) va bog'liqliklar (`node_modules/`, `__pycache__/`) Git tomonidan kuzatilmasligi va repozitoriyga yuklanmasligini ta'minlaydi.

**5. Private repozitoriy qachon ma'qul?**  
Private repozitoriy loyiha tijoriy sirga ega bo'lganda, mijozning ichki ma'lumotlari yoki yopiq biznes-logikasi saqlanganda, shuningdek dastur kodi faqat tor doiradagi jamoa a'zolari uchun ochiq bo'lishi kerak bo'lgan hollarda ma'qul hisoblanadi.

---

## 6. Xulosa

Ushbu L1 laboratoriya mashg'uloti davomida "Avtoservis boshqaruv tizimi" loyihasi uchun to'liq loyiha xartiyasi (`docs/project-charter.md`), `README.md` va `.gitignore` fayllari ishlab chiqildi hamda Git orqali 3 ta mazmunli commit bilan versiyalandi. Amaliyot jarayonida ehtiyot qismlar va ta'mirlash buyurtmalari kabi keng funksional talablarni 4 haftalik MVP doirasiga sig'dirish muammosi yuzaga keldi; bu muammo aniq Scope/Out-of-Scope chegaralari va o'lchanadigan KPI ko'rsatkichlarini belgilash orqali hal etildi. Natijada loyiha GitHub'ga yuklash va keyingi bosqichlarda dasturlashni boshlash uchun to'liq tayyor holatga keltirildi.
