# Avtoservis boshqaruv tizimi (AutoService Management System)

Avtomobillar, mijozlar, ta'mirlash ishlari, ehtiyot qismlar va to'lovlarni markazlashtirilgan tarzda boshqarish uchun mo'ljallangan veb-tizim loyihasi.

> **Fan:** Loyiha boshqaruvi (1-laboratoriya ishi — L1)  
> **OTM:** Abu Rayhon Beruniy nomidagi Urganch davlat universiteti  
> **Talaba:** Juraqulov Bunyod (234-guruh)

---

## 1. Loyihaning maqsadi

Ushbu loyihaning asosiy maqsadi — avtoservis ustaxonalarida kundalik ish jarayonlarini raqamlashtirish va yagona veb-tizimga birlashtirishdir. Tizim quyidagi muammolarni hal qiladi:
- Mijozlar va ularning avtomobillari haqidagi ma'lumotlarni tartibli saqlash;
- Ta'mirlash buyurtmalarini (buyurtma-naryadlarni) ro'yxatga olish va bajarilish holatini kuzatish;
- Ehtiyot qismlar omboridagi qoldiqlarni avtomatik hisobga olish;
- Ko'rsatilgan xizmatlar va sarflangan detallar bo'yicha to'lovlarni shaffof hisoblash.

### Asosiy modullar (MVP)
1. **Mijozlar boshqaruvi:** mijoz profili, telefon raqami, murojaatlar tarixi.
2. **Avtomobillar bazasi:** rusumi, modeli, yili, davlat raqami, VIN-kodi va yurgan masofasi.
3. **Ta'mirlash ishlari (Buyurtma-naryad):** nosozlik tavsifi, mas'ul usta, ishlar ro'yxati va status (*Kutilmoqda → Jarayonda → Tayyor → Topshirildi*).
4. **Ehtiyot qismlar ombori:** detal nomi, artikuli, miqdori, narxi va buyurtmaga biriktirilganda qoldiqni kamaytirish.
5. **To'lovlar va hisobot:** ish haqi + ehtiyot qismlar summasini hisoblash, to'lov turi (naqd/karta) va chek chiqarish.

---

## 2. O'rnatish (Installation)

Loyihani lokal kompyuterga yuklab olish va sozlash uchun quyidagi qadamlarni bajaring:

1. **Repozitoriyani klonlash:**
   ```bash
   git clone https://github.com/palatakadastr58-crypto/avtoservis-boshqaruv-tizimi.git
   cd avtoservis-boshqaruv-tizimi
   ```

2. **Muhit o'zgaruvchilarini sozlash:**
   Loyiha ildizida `.env` faylini yarating (ushbu fayl `.gitignore` orqali Git kuzatuvidan chiqarilgan):
   ```env
   APP_ENV=development
   PORT=8000
   DB_URL=sqlite:///./autoservice.db
   SECRET_KEY=your_secret_key_here
   ```

3. **Bog'liqliklarni o'rnatish va ishga tushirish (keyingi bosqichlarda):**
   Keyingi laboratoriya va amaliy mashg'ulotlarda backend hamda frontend modullari qo'shilgach, loyiha paketlari o'rnatilib server ishga tushiriladi.

---

## 3. Foydalanish (Usage)

Tizim rollarga asoslangan kirish huquqi bilan ishlaydi:
- **Administrator:** tizim sozlamalari, xodimlar ro'yxati, xizmatlar narxnomasi va umumiy moliyaviy hisobotlarni boshqaradi.
- **Qabul menejeri:** mijoz va avtomobilni ro'yxatga oladi, yangi ta'mirlash buyurtmasini ochadi hamda yakunda to'lovni qabul qiladi.
- **Usta (Mexanik):** o'ziga biriktirilgan buyurtmalarni ko'radi, bajarilgan ishlarni va sarflangan ehtiyot qismlarni belgilaydi, buyurtma statusini yangilaydi.
- **Omborchi:** ehtiyot qismlar kirimi va chiqimini yuritadi, kam qolgan detallarni nazorat qiladi.

### Hujjatlar
- Loyiha xartiyasi: [`docs/project-charter.md`](docs/project-charter.md)
- Texnik topshiriq (TZ): [`docs/texnik-topshiriq.md`](docs/texnik-topshiriq.md)
- Product Backlog (L2): [`docs/product-backlog.md`](docs/product-backlog.md)
- Sprint 1 Rejasi (L3): [`docs/sprint-1.md`](docs/sprint-1.md)
- WBS, Gantt va Risk registri (L4): [`docs/gantt-and-risks.md`](docs/gantt-and-risks.md)
- L1 Laboratoriya hisoboti: [`docs/L1-hisobot.md`](docs/L1-hisobot.md)
- L2 Laboratoriya hisoboti: [`docs/L2-hisobot.md`](docs/L2-hisobot.md)
- L3 Laboratoriya hisoboti: [`docs/L3-hisobot.md`](docs/L3-hisobot.md)
- L4 Laboratoriya hisoboti: [`docs/L4-hisobot.md`](docs/L4-hisobot.md)

---

## 4. Jamoa (Team)

| F.I.Sh. | Guruh | Roli | OTM |
|---|---|---|---|
| **Juraqulov Bunyod** | 234-guruh | Loyiha rahbari va dasturchi | Abu Rayhon Beruniy nomidagi Urganch davlat universiteti |

---

## 5. Litsenziya

Ushbu loyiha o'quv-amaliy maqsadlarda yaratilgan.
