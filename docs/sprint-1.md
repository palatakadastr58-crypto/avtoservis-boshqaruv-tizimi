# Sprint 1 Rejasi va Jira Scrum Boshqaruvi

**Loyiha nomi:** Avtoservis boshqaruv tizimi  
**Jira loyiha kaliti:** `ABT` (*Avtoservis Boshqaruv Tizimi*)  
**Loyiha turi:** Scrum  
**Talaba:** Juraqulov Bunyod (234-guruh)  
**Sana:** 09.12.2026  

---

## 1. Product Backlog (Jira'dagi 8 ta Issue)

| Jira Key | GitHub Issue | User Story / Vazifa | Priority | Story Point | Holat (Boshlang'ich) | Sprint |
|---|---|---|---|---|---|---|
| `ABT-1` | `#2` | Mijoz va avtomobilni ro'yxatga olish (`US-01`) | High | **3 SP** | To Do | Sprint 1 |
| `ABT-2` | `#3` | Ta'mirlash buyurtma-naryadini ochish (`US-02`) | High | **3 SP** | To Do | Sprint 1 |
| `ABT-3` | `#5` | To'lov qabul qilish va chek chiqarish (`US-03`) | High | **5 SP** | To Do | Backlog |
| `ABT-4` | `#3` | Usta buyurtma statusini yangilashi (`US-04`) | High | **2 SP** | To Do | Sprint 1 |
| `ABT-5` | `#4` | Buyurtmaga ehtiyot qism biriktirish va qoldiq kamayishi (`US-05`) | Highest | **8 SP** | To Do | Backlog |
| `ABT-6` | `#4` | Ombor kirimi va minimal qoldiq nazorati (`US-06`) | Medium | **5 SP** | To Do | Backlog |
| `ABT-7` | `#1` | Login sahifasi va foydalanuvchi rollarini boshqarish (`US-07`) | Highest | **3 SP** | To Do | Sprint 1 |
| `ABT-8` | `#5` | Kunlik/oylik moliyaviy hisobotlar (`US-08`) | Low | **5 SP** | To Do | Backlog |

---

## 2. Sprint 1 tafsilotlari

- **Sprint nomi:** `ABT Sprint 1`
- **Davomiyligi:** 2 hafta (09.12.2026 — 23.12.2026)
- **Sprint Goal (Maqsadi):**  
  *«Avtoservis tizimining asosiy kirish (`Login`), mijoz/avtomobil ro'yxatga olish va ta'mirlash buyurtmasi oqimini ishga tushirish.»*

### Sprint 1 ga tanlangan 4 ta Issue (Jami: 11 SP)
1. **`ABT-7` (3 SP, Highest):** Login sahifasi va rollar boshqaruvi (`feature/login` branchi)
2. **`ABT-1` (3 SP, High):** Mijoz va avtomobilni ro'yxatga olish
3. **`ABT-2` (3 SP, High):** Ta'mirlash buyurtma-naryadini ochish
4. **`ABT-4` (2 SP, High):** Usta buyurtma statusini yangilashi

### Sprint 1 dan kutilayotgan 3 ta natija
1. Xodimlar (`Admin`, `Qabul menejeri`, `Usta`, `Omborchi`) tizimga xavfsiz login qila oladi va rolga mos bo'limlarga kiradi;
2. Qabul menejeri yangi mijoz va avtomobilni bazaga kiritib, ta'mirlash buyurtma-naryadini ochadi;
3. Usta o'ziga biriktirilgan buyurtmalar ro'yxatini ko'rib, statusni `Kutilmoqda → Jarayonda → Tayyor` holatiga o'tkaza oladi.

### Sprint 1 ga Issue tanlash asosi
- **Texnik bog'liqlik:** Autentifikatsiya (`ABT-7`) va mijoz/avtomobil bazasi (`ABT-1`) tayyor bo'lmasdan turib, ehtiyot qism (`ABT-5`) va to'lov (`ABT-3`) modullarini ulab bo'lmaydi.
- **Jamoa sig'imi (Velocity):** 2 haftalik birinchi sprintda 1–2 kishilik o'quv jamoasi uchun **11 SP** optimal yuklama hisoblanadi (`8 SP` li `ABT-5` va `5 SP` li `ABT-3` 2-sprintga qoldirildi).
