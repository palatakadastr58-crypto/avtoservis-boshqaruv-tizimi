# Loyiha xartiyasi (Project Charter)

**Loyiha nomi:** Avtoservis boshqaruv tizimi (`avtoservis-boshqaruv-tizimi`)  
**Talaba:** Juraqulov Bunyod  
**Guruh:** 234-guruh  
**OTM:** Abu Rayhon Beruniy nomidagi Urganch davlat universiteti  
**Sana:** 09.12.2026  

---

## 1. Loyiha nomi va muammo bayonoti

**Loyiha nomi:** Avtoservis boshqaruv tizimi — avtomobillar, mijozlar, ta'mirlash ishlari, ehtiyot qismlar va to'lovlarni boshqarish veb-tizimi.

**Muammo bayonoti:**  
Hozirgi vaqtda ko'plab avtoservislarda mijozlar ro'yxati, avtomobil ma'lumotlari, ta'mirlash buyurtmalari (buyurtma-naryadlar), ehtiyot qismlar ombori qoldiqlari hamda to'lovlar qog'oz daftarlarda yoki tarqoq elektron jadvallarda yuritilmoqda. Natijada:
- Avtomobilning oldingi ta'mirlash tarixini tez topish qiyinlashadi;
- Ehtiyot qismlar qoldig'i va sarfini aniq kuzatish imkoni bo'lmaydi;
- Mijozlar uchun xizmat narxini hisoblashda xatoliklar yuzaga keladi va xizmat ko'rsatish vaqti cho'ziladi.

---

## 2. Loyiha xartiyasi jadvali

| Parametr | Tavsifi |
|---|---|
| **Loyiha nomi** | Avtoservis boshqaruv tizimi |
| **Maqsad** | Avtomobillar, mijozlar, ta'mirlash ishlari, ehtiyot qismlar va to'lovlar hisobini yagona veb-tizimda markazlashtirish va avtomatlashtirish |
| **Asosiy natija** | 4 hafta ichida asosiy rollar uchun ishlaydigan MVP veb-ilova, loyiha hujjatlari (`README.md`, `project-charter.md`) va GitHub repozitoriy |
| **Foydalanuvchilar** | Administrator (rahbar), Qabul menejeri (kassir), Usta (mexanik), Omborchi, Mijoz |
| **Muddat** | 4 hafta (28 kalendar kun) |
| **Resurslar** | 1 nafar ishlab chiquvchi (Juraqulov Bunyod), VS Code, Git, GitHub, zamonaviy brauzer |
| **Xatarlar** | Talablarning loyiha davomida o'zgarishi; ehtiyot qismlar birligi va narxini kiritishdagi nomuvofiqlik; vaqt cheklovi |
| **Mas'ul shaxs** | Loyiha rahbari — Juraqulov Bunyod (234-guruh) |

---

## 3. Loyiha qamrovi (Scope)

### Qamrovga kiradi (In-Scope)
- Tizimga kirish (Login) va rollar bo'yicha huquqlarni ajratish;
- Mijozlar bazasini yuritish (qo'shish, tahrirlash, qidirish);
- Avtomobillarni ro'yxatga olish (davlat raqami, VIN, rusumi, egasiga bog'lash);
- Ta'mirlash buyurtmalarini yaratish, ustaga biriktirish va statusini yangilash (*Kutilmoqda → Jarayonda → Tayyor → Topshirildi*);
- Ehtiyot qismlar ombori hisobini yuritish (kirim, chiqim, qoldiqni avtomatik kamaytirish);
- To'lovlarni qayd etish (naqd/plastik karta), umumiy summani avtomatik hisoblash va chek/hisobot shakllantirish.

### Qamrovga kirmaydi (Out-of-Scope)
- Android va iOS uchun alohida mobil ilova yaratish;
- Click, Payme yoki Uzum kabi onlayn to'lov tizimlari bilan real vaqtda integratsiya qilish;
- Soliq organlarining E-faktura / OFD tizimlari bilan avtomatik integratsiya;
- Avtomobil GPS-trekerlari va OBD-II diagnostika qurilmalariga to'g'ridan-to'g'ri ulanish;
- Ko'p filialli yirik tarmoq uchun murakkab ERP buxgalteriya moduli.

---

## 4. Manfaatdor tomonlar (Stakeholders)

| № | Manfaatdor tomon | Loyihadagi roli | Asosiy manfaati | Ta'sir darajasi |
|---|---|---|---|---|
| 1 | **Avtoservis rahbari (Egasi)** | Buyurtmachi / Sponsor | Daromad, xarajat va ustaxona yuklamasini shaffof nazorat qilish | Yuqori |
| 2 | **Qabul menejeri / Kassir** | Asosiy foydalanuvchi | Mijoz va avtomobilni tez ro'yxatdan o'tkazish, xatosiz chek chiqarish | Yuqori |
| 3 | **Avtomexanik / Usta** | Foydalanuvchi | Biriktirilgan buyurtmalar ro'yxatini aniq ko'rish, qilingan ishni qayd etish | O'rta |
| 4 | **Omborchi** | Foydalanuvchi | Ehtiyot qismlar qoldig'i va sarfini real vaqtda kuzatib borish | O'rta |
| 5 | **Mijoz (Avtomobil egasi)** | Tashqi manfaatdor | Sifatli xizmat, shaffof narx va ta'mirlash tarixini bilish | Past / O'rta |
| 6 | **Juraqulov Bunyod** | Loyiha rahbari / Dasturchi | Loyihani o'z vaqtida, sifatli MVP holatida yakunlash va himoya qilish | Yuqori |

---

## 5. O'lchanadigan muvaffaqiyat mezonlari (KPI)

1. **MVP tayyorligi:** 4 hafta yakunida 4 ta asosiy rol (Administrator, Qabul menejeri, Usta, Omborchi) uchun barcha asosiy funksiyalar 100% ishlaydi.
2. **Sinov hajmi:** Kamida 15 ta sinov mijoz, 20 ta avtomobil va 25 ta ta'mirlash buyurtmasi tizimda xatosiz rasmiylashtiriladi.
3. **Tezkorlik:** Yangi mijoz, avtomobil va ta'mirlash buyurtmasini ro'yxatga olish vaqti 2 daqiqadan oshmaydi.
4. **Hisob-kitob aniqligi:** Ta'mirlash xizmatlari, sarflangan ehtiyot qismlar va yakuniy to'lov summasi 100% aniqlikda avtomatik hisoblanadi.

---

## 6. 4 haftalik taxminiy bosqichlar (Milestones)

| Bosqich | Muddat | Asosiy vazifalar | Kutilayotgan natija |
|---|---|---|---|
| **1-hafta: Talablar va rejalashtirish** | 1–7-kunlar | Muammoni o'rganish, xartiya tuzish, GitHub repozitoriy va Issues ochish | Tasdiqlangan xartiya va sozlangan repozitoriy |
| **2-hafta: Interfeys va Ma'lumotlar bazasi** | 8–14-kunlar | ER-diagramma (Mijoz, Avto, Buyurtma, Qism, To'lov), UI maketlar | Tayyor DB sxemasi va asosiy sahifa maketlari |
| **3-hafta: Backend va Asosiy mantiq** | 15–21-kunlar | Autentifikatsiya, CRUD API, ombor qoldig'i va to'lov hisoblash logikasi | Ishlaydigan backend va frontend integratsiyasi |
| **4-hafta: Testlash va Namoyish** | 22–28-kunlar | Sinov ma'lumotlari bilan testlash, xatolarni tuzatish, hujjatlarni yakunlash | Tayyor MVP va himoya namoyishi (Demo) |

---

## 7. GitHub Issues va Labellar rejasi

Loyiha vazifalarini kuzatish uchun GitHub Issues bo'limida 2 ta asosiy label (`feature`, `documentation`) hamda 5 ta vazifa (Issue) rejalashtirildi:

| № | Issue sarlavhasi | Label | Holati / Havola (GitHub'ga joylangach to'ldiriladi) |
|---|---|---|---|
| 1 | `[Auth] Login sahifasi va foydalanuvchi rollarini sozlash` | `feature` | `https://github.com/palatakadastr58-crypto/avtoservis-boshqaruv-tizimi/issues/1` |
| 2 | `[Mijoz/Avto] Mijozlar va avtomobillar bazasini yaratish` | `feature` | `https://github.com/palatakadastr58-crypto/avtoservis-boshqaruv-tizimi/issues/2` |
| 3 | `[Ta'mirlash] Ta'mirlash buyurtmalari (buyurtma-naryad) modulini yaratish` | `feature` | `https://github.com/palatakadastr58-crypto/avtoservis-boshqaruv-tizimi/issues/3` |
| 4 | `[Ombor] Ehtiyot qismlar hisobi va qoldiq nazorati` | `feature` | `https://github.com/palatakadastr58-crypto/avtoservis-boshqaruv-tizimi/issues/4` |
| 5 | `[Moliya] To'lovlarni qayd etish, chek va hujjatlashtirish` | `feature`, `documentation` | `https://github.com/palatakadastr58-crypto/avtoservis-boshqaruv-tizimi/issues/5` |
