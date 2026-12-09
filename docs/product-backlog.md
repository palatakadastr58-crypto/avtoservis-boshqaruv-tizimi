# Product Backlog va Planning Poker protokoli

**Loyiha nomi:** Avtoservis boshqaruv tizimi (`avtoservis-boshqaruv-tizimi`)  
**Talaba:** Juraqulov Bunyod (234-guruh)  
**OTM:** Abu Rayhon Beruniy nomidagi Urganch davlat universiteti  
**Sana:** 09.12.2026  

---

## 1. Asosiy rollar

1. **Qabul menejeri (Kassir)** — mijoz va avtomobillarni ro'yxatga oladi, buyurtma-naryad ochadi, to'lov qabul qiladi.
2. **Usta (Mexanik) / Omborchi** — ta'mirlash ishlarini bajaradi, statusni yangilaydi, ehtiyot qismlar sarfi va qoldig'ini boshqaradi.
3. **Administrator** — xodimlar va rollarni boshqaradi, narxnoma hamda moliyaviy hisobotlarni nazorat qiladi.

---

## 2. User Story'lar va Acceptance Criteria (8 ta)

### Qabul menejeri (Kassir) roli bo'yicha

- **US-01:** *Men **Qabul menejeri** sifatida yangi mijoz va uning avtomobilini tizimga kiritishni xohlayman, shunda keyingi murojaatlarda ularning tarixini bir zumda topa olaman.*  
  **Acceptance Criteria:**
  1. Mijoz F.I.Sh. (`majburiy`) va telefon raqami (`+998...` formati) tekshiriladi;
  2. Avtomobil davlat raqami unikal bo'lishi shart (takroriy raqam kiritilsa ogohlantirish chiqadi);
  3. Saqlash bosilganda ma'lumotlar bazasiga yoziladi va mijoz kartasida avtomobil ko'rinadi.

- **US-02:** *Men **Qabul menejeri** sifatida avtomobil uchun ta'mirlash buyurtmasi (buyurtma-naryad) ochib ustaga biriktirishni xohlayman, shunda ish jarayoni rasmiy navbatga qo'yiladi.*  
  **Acceptance Criteria:**
  1. Buyurtma yaratishda avtomobil, nosozlik tavsifi va mas'ul usta majburiy tanlanadi;
  2. Yangi yaratilgan buyurtma avtomatik ravishda `"Kutilmoqda"` statusini oladi;
  3. Buyurtma ochilgandan so'ng u tanlangan ustaning ish ro'yxatida darhol ko'rinadi.

- **US-03:** *Men **Qabul menejeri** sifatida yakunlangan buyurtma bo'yicha to'lovni qayd etib chek chiqarishni xohlayman, shunda mijoz bilan hisob-kitob shaffof va xatosiz bo'ladi.*  
  **Acceptance Criteria:**
  1. Jami summa (`Ish haqi + Ehtiyot qismlar summasi`) avtomatik hisoblanadi;
  2. Naqd, plastik karta yoki qisman to'lov turlari qo'llab-quvvatlanadi va status (`To'lanmagan / Qisman / To'langan`) yangilanadi;
  3. To'lov saqlangach chop etishga tayyor chek/kvitansiya shakllanadi.

### Usta (Mexanik) va Omborchi rollari bo'yicha

- **US-04:** *Men **Usta (Mexanik)** sifatida o'zimga biriktirilgan buyurtmalarni ko'rib, bajarilish statusini yangilashni xohlayman, shunda menejer avtomobil holatini bilib turadi.*  
  **Acceptance Criteria:**
  1. Usta faqat o'ziga biriktirilgan buyurtmalar ro'yxatini ko'radi;
  2. Status faqat ketma-ketlik bo'yicha o'zgaradi: `Kutilmoqda → Jarayonda → Tayyor`;
  3. Status o'zgarganda vaqti (`updated_at`) avtomatik qayd etiladi.

- **US-05:** *Men **Usta** sifatida ta'mirlash buyurtmasiga sarflangan ehtiyot qismlarni biriktirishni xohlayman, shunda ombor qoldig'i va buyurtma narxi avtomatik yangilanadi.*  
  **Acceptance Criteria:**
  1. Tanlangan detal miqdori ombordagi joriy qoldiqdan oshmasligi tekshiriladi (manfiy qoldiqqa yo'l qo'yilmaydi);
  2. Saqlanganda ombor qoldig'i sarflangan miqdorga tranzaksiya ichida kamayadi;
  3. Buyurtmaning `parts_cost` va `total_cost` summalari avtomatik qayta hisoblanadi.

- **US-06:** *Men **Omborchi** sifatida ehtiyot qismlar kirimini kiritish va kam qolgan detallarni ko'rishni xohlayman, shunda ustaxona kerakli detalsiz qolib ketmaydi.*  
  **Acceptance Criteria:**
  1. Yangi detal qo'shishda nomi, artikuli (`SKU`), o'lchov birligi, kirim/sotuv narxi va `min_qty` kiritiladi;
  2. Qoldiq `stock_qty <= min_qty` bo'lgan detallar ro'yxatda qizil ogohlantirish belgisi bilan ajratiladi;
  3. Kirim kiritilganda joriy qoldiq avtomatik ko'payadi va kirim tarixi saqlanadi.

### Administrator roli bo'yicha

- **US-07:** *Men **Administrator** sifatida xodimlar akkauntini yaratish va ularga rol biriktirishni xohlayman, shunda har bir xodim faqat o'z vakolatiga mos bo'limlarga kira oladi.*  
  **Acceptance Criteria:**
  1. Login va parol tekshiruvi backend'da bajariladi, parol xeshlangan holda saqlanadi;
  2. 4 ta rol (`Admin`, `Qabul menejeri`, `Usta`, `Omborchi`) bo'yicha ruxsatlar ajratiladi;
  3. Ruxsatsiz sahifaga kirishga urinilganda `403 Forbidden` xabari qaytariladi.

- **US-08:** *Men **Administrator** sifatida kunlik va oylik tushum hamda bajarilgan buyurtmalar hisobotini ko'rishni xohlayman, shunda avtoservis daromadini tahlil qila olaman.*  
  **Acceptance Criteria:**
  1. Sana oralig'i (`dan — gacha`) bo'yicha filtrlash ishlaydi;
  2. Hisobotda jami buyurtmalar soni, naqd/karta kesimidagi tushum va ish haqi/ehtiyot qism ulushi ko'rsatiladi;
  3. Natijani CSV yoki bosma shaklga eksport qilish mumkin.

---

## 3. Tartiblangan Product Backlog

| Ustuvorlik | ID | Qisqacha nomi | Rol | Qiymat | Story Point | Mas'ul |
|---|---|---|---|---|---|---|
| P1 (Yuqori) | `US-07` | Login va rollar boshqaruvi | Administrator | Yuqori | **3 SP** | Juraqulov Bunyod |
| P1 (Yuqori) | `US-01` | Mijoz va avtomobilni ro'yxatga olish | Qabul menejeri | Yuqori | **3 SP** | Juraqulov Bunyod |
| P1 (Yuqori) | `US-02` | Buyurtma-naryad ochish | Qabul menejeri | Yuqori | **3 SP** | Juraqulov Bunyod |
| P1 (Yuqori) | `US-04` | Buyurtma statusini yangilash | Usta | Yuqori | **2 SP** | Juraqulov Bunyod |
| P1 (Yuqori) | `US-05` | Ehtiyot qism biriktirish va qoldiq kamayishi | Usta | Yuqori | **8 SP** | Juraqulov Bunyod |
| P1 (Yuqori) | `US-03` | To'lov qabul qilish va chek chiqarish | Qabul menejeri | Yuqori | **5 SP** | Juraqulov Bunyod |
| P2 (O'rta) | `US-06` | Ombor kirimi va minimal qoldiq nazorati | Omborchi | O'rta | **5 SP** | Juraqulov Bunyod |
| P3 (Past) | `US-08` | Kunlik/oylik moliyaviy hisobotlar | Administrator | O'rta | **5 SP** | Juraqulov Bunyod |

**Jami Story Point (Backlog umumiy hajmi):** `3 + 3 + 3 + 2 + 8 + 5 + 5 + 5 =` **34 SP**.
