# TEXNIK TOPSHIRIQ (TZ)

**Loyiha nomi:** Avtoservis boshqaruv tizimi (`avtoservis-boshqaruv-tizimi`)  
**Qisqacha mazmuni:** Avtomobillar, mijozlar, ta'mirlash ishlari, ehtiyot qismlar va to'lovlarni boshqarish veb-tizimi  
**OTM:** Abu Rayhon Beruniy nomidagi Urganch davlat universiteti  
**Ishlab chiquvchi:** Juraqulov Bunyod (234-guruh)  
**Repozitoriy:** https://github.com/palatakadastr58-crypto/avtoservis-boshqaruv-tizimi  
**Sana:** 09.12.2026  

---

## 1. Umumiy ma'lumotlar va maqsad

### 1.1. Tizimni yaratishdan maqsad
Avtoservis ustaxonalarida mijozlar murojaatlari, avtomobillar texnik tarixi, ta'mirlash buyurtmalari (buyurtma-naryadlar), ehtiyot qismlar ombori qoldiqlari hamda to'lovlar hisobini yagona veb-tizimga birlashtirish, qo'lda hisoblash xatolarini bartaraf etish va xizmat ko'rsatish tezligini oshirish.

### 1.2. Hal qilinadigan muammolar
- Mijoz va avtomobil ma'lumotlarining qog'oz daftarlarda yoki tarqoq jadvallarda yo'qolib qolishi;
- Ehtiyot qismlar sarfi va ombor qoldig'ini real vaqtda nazorat qilib bo'lmasligi;
- Ta'mirlash jarayoni qaysi bosqichda ekanligini (navbatda, jarayonda, tayyor) tezkor kuzatish imkoni yo'qligi;
- Ish haqi va ehtiyot qismlar narxini qo'lda qo'shishda yuzaga keladigan moliyaviy xatoliklar.

---

## 2. Loyiha chegarasi (Scope va Out-of-Scope)

### 2.1. Tizimga kiritiladi (In-Scope)
- Rollarga asoslangan tizimga kirish (Autentifikatsiya va avtorizatsiya);
- Mijozlar ma'lumotlar bazasi (CRUD + qidiruv);
- Avtomobillar bazasi (mijozga biriktirish, davlat raqami, VIN, rusum, probeg);
- Ta'mirlash buyurtmalari (buyurtma-naryad) va status boshqaruvi;
- Ehtiyot qismlar ombori (kirim, chiqim, buyurtmaga biriktirish, kam qoldiq ogohlantirishi);
- To'lovlarni qayd etish (naqd / plastik karta / o'tkazma), chek chiqarish va kunlik/oylik hisobot.

### 2.2. Tizimga kiritilmaydi (Out-of-Scope, 1-bosqich MVP uchun)
- Android / iOS mobil ilovalar;
- Click, Payme, Uzum kabi tashqi onlayn to'lov tizimlari bilan avtomatik integratsiya;
- Soliq organlarining E-faktura / OFD tizimlari bilan integratsiya;
- OBD-II diagnostika yoki GPS-treker qurilmalariga to'g'ridan-to'g'ri ulanish.

---

## 3. Foydalanuvchi rollari va huquqlari

| Rol | Asosiy vazifalari | Ruxsat etilgan modullar |
|---|---|---|
| **Administrator** | Tizimni to'liq boshqarish, xodimlar va xizmatlar narxnomasini kiritish, moliyaviy hisobotlarni ko'rish | Barcha modullar (to'liq ruxsat) |
| **Qabul menejeri (Kassir)** | Mijoz va avtomobilni ro'yxatga olish, buyurtma ochish, to'lov qabul qilish va chek chiqarish | Mijozlar, Avtomobillar, Buyurtmalar, To'lovlar |
| **Usta (Mexanik)** | O'ziga biriktirilgan buyurtmalarni ko'rish, bajarilgan ishlar va ehtiyot qismlarni kiritish, statusni yangilash | Buyurtmalar (faqat o'ziniki), Ehtiyot qismlar (tanlash) |
| **Omborchi** | Yangi ehtiyot qismlarni kirim qilish, qoldiq va narxlarni yangilash, kam qolgan detallarni nazorat qilish | Ehtiyot qismlar ombori |

---

## 4. Funksional talablar

### FT-1. Autentifikatsiya va xavfsiz kirish (Issue #1)
- Foydalanuvchi login (`username`) va parol orqali tizimga kiradi;
- Har bir foydalanuvchi o'z roliga mos boshqaruv paneliga yo'naltiriladi;
- Ruxsat etilmagan sahifa yoki amalga murojaat qilinganda tizim kirishni bloklaydi (`403 Forbidden`).

### FT-2. Mijozlar boshqaruvi (Issue #2)
- Yangi mijoz qo'shish (F.I.Sh., telefon raqami, izoh);
- Mijozni ismi yoki telefon raqami bo'yicha tezkor qidirish;
- Mijozning barcha avtomobillari va oldingi ta'mirlash tarixini bitta sahifada ko'rish.

### FT-3. Avtomobillar bazasi (Issue #2)
- Har bir avtomobilni egasiga (mijozga) biriktirish (`1 mijoz → ko'p avtomobil`);
- Maydonlar: davlat raqami (unikal), VIN-kod, rusumi/modeli, ishlab chiqarilgan yili, joriy yurgan masofasi (km);
- Davlat raqami bo'yicha tezkor qidiruv.

### FT-4. Ta'mirlash ishlari / Buyurtma-naryad (Issue #3)
- Yangi buyurtma yaratishda avtomobil, mijoz shikoyati (nosozlik tavsifi), mas'ul usta va taxminiy ish haqi kiritiladi;
- Buyurtma quyidagi qat'iy holatlar bo'yicha harakatlanadi:  
  `Kutilmoqda` → `Jarayonda` → `Tayyor` → `Topshirildi` (yoki `Bekor qilindi`);
- Bajarilgan ishlar va qo'shilgan ehtiyot qismlar asosida umumiy summa avtomatik yangilanadi.

### FT-5. Ehtiyot qismlar ombori (Issue #4)
- Har bir detal uchun: nomi, artikul (SKU), o'lchov birligi (`dona`, `litr`, `komplekt`), kirim narxi, sotuv narxi, ombordagi qoldiq va minimal chegara (`min_qty`) saqlanadi;
- Buyurtma-naryadga ehtiyot qism biriktirilganda ombor qoldig'i avtomatik kamayadi;
- Agar so'ralgan miqdor ombordagi qoldiqdan katta bo'lsa, tizim xato xabari chiqaradi va manfiy qoldiqqa yo'l qo'ymaydi;
- Qoldiq minimal chegaradan kamaysa (`stock_qty <= min_qty`), omborchiga ogohlantirish ko'rsatiladi.

### FT-6. To'lovlar va hisobotlar (Issue #5)
- Buyurtma summasi avtomatik hisoblanadi: `Jami summa = Ish haqi + Ehtiyot qismlar summasi`;
- To'lov turlari: `Naqd`, `Plastik karta`, `Bank o'tkazmasi`;
- Qisman va to'liq to'lovni qo'llab-quvvatlash; to'lov holati avtomatik belgilanadi (`To'lanmagan` / `Qisman to'langan` / `To'langan`);
- Mijoz uchun chop etishga tayyor chek/kvitansiya shakllantirish;
- Administrator uchun kunlik, haftalik va oylik tushum hisobotlarini ko'rish.

---

## 5. Ma'lumotlar bazasi tuzilishi (Asosiy jadvallar)

| Jadval nomi | Asosiy ustunlar | Vazifasi |
|---|---|---|
| `users` | `id`, `full_name`, `username`, `password_hash`, `role`, `is_active` | Tizim xodimlari va rollari |
| `clients` | `id`, `full_name`, `phone`, `notes`, `created_at` | Mijozlar bazasi |
| `cars` | `id`, `client_id` (FK), `plate_number`, `vin`, `brand_model`, `year`, `mileage` | Avtomobillar ro'yxati |
| `repair_orders` | `id`, `car_id` (FK), `mechanic_id` (FK), `complaint`, `status`, `labor_cost`, `parts_cost`, `total_cost`, `created_at`, `completed_at` | Ta'mirlash buyurtma-naryadlari |
| `parts` | `id`, `name`, `sku`, `unit`, `purchase_price`, `sale_price`, `stock_qty`, `min_qty` | Ehtiyot qismlar ombori |
| `order_parts` | `id`, `order_id` (FK), `part_id` (FK), `qty`, `unit_price`, `subtotal` | Buyurtmaga sarflangan detallar |
| `payments` | `id`, `order_id` (FK), `amount`, `method`, `paid_at`, `received_by` (FK) | To'lovlar tarixi |

---

## 6. Nofunksional talablar

1. **Ishlash tezligi:** Asosiy sahifalar va qidiruv natijalari 2 soniyadan oshmagan vaqtda yuklanishi kerak; yangi buyurtma ochish 2 daqiqadan ko'p vaqt olmasligi lozim.
2. **Xavfsizlik:** Parollar ochiq holda saqlanmaydi (xeshlash majburiy); maxfiy kalitlar `.env` faylida saqlanadi va `.gitignore` orqali himoyalanadi; rollar tekshiruvi server (backend) darajasida amalga oshiriladi.
3. **Ma'lumotlar yaxlitligi:** Ombor qoldig'ini kamaytirish va to'lovni saqlash amallari tranzaksiya ichida bajariladi (xatolik yuz bersa bekor qilinadi).
4. **Foydalanish qulayligi (UI/UX):** Interfeys o'zbek tilida, sodda, ham kompyuter, ham planshet/telefon ekraniga moslashuvchan (responsive) bo'lishi kerak.

---

## 7. Tavsiya etilgan texnologiyalar (Texnik stek)

- **Frontend:** HTML5, CSS3, Bootstrap / Tailwind CSS, JavaScript (yoki React)
- **Backend:** Python (FastAPI / Django) yoki Node.js (Express)
- **Ma'lumotlar bazasi:** SQLite (ishlab chiqish va MVP uchun) / PostgreSQL (asosiy muhit uchun)
- **Versiya boshqaruvi va vazifalar:** Git, GitHub, GitHub Issues

---

## 8. Qabul qilish mezonlari (Acceptance Criteria)

Loyiha MVP bosqichi quyidagi shartlar bajarilganda qabul qilingan hisoblanadi:
1. 4 ta asosiy rol (`Admin`, `Qabul menejeri`, `Usta`, `Omborchi`) tizimga kirib o'z vazifalarini xatosiz bajara oladi;
2. Kamida 15 ta sinov mijoz, 20 ta avtomobil va 25 ta buyurtma-naryad bazada yaratilib, to'liq sikl (*qabul → ta'mirlash → ehtiyot qism chiqimi → to'lov*) tekshirilgan;
3. Ehtiyot qismlar ombori qoldig'i va yakuniy to'lov summasi 100% aniqlikda avtomatik hisoblanadi;
4. Barcha asosiy kod va hujjatlar GitHub repozitoriyasida (`Issues #1–#5` bilan bog'langan holda) joylashtirilgan.
