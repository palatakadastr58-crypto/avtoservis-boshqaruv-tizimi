# LABORATORIYA ISHI HISOBOTI

---

**O'zbekiston Respublikasi Oliy ta'lim, fan va innovatsiyalar vazirligi**  
**Abu Rayhon Beruniy nomidagi Urganch davlat universiteti**  

- **Fan:** Loyiha boshqaruvi  
- **Laboratoriya mashg'uloti:** L3 — Jira'da sprint va backlog sozlash. Git branch va Pull Request amaliyoti  
- **Loyiha mavzusi:** Avtoservis boshqaruv tizimi *(Avtomobillar, mijozlar, ta'mirlash ishlari, ehtiyot qismlar va to'lovlarni boshqarish)*  
- **Bajardi:** Juraqulov Bunyod  
- **Guruh:** 234-guruh  
- **Sana:** 10.12.2026  

---

## 1. Ishning maqsadi va foydalanilgan dasturiy vositalar

**Ishning maqsadi:**  
«Avtoservis boshqaruv tizimi» loyihasining birinchi sprint ishlarini **Jira Cloud** (Scrum loyiha, Backlog va Sprint Board) orqali rejalashtirish hamda **GitHub**’da alohida `feature/login` branchi, merge conflict amaliyoti va **Pull Request** review jarayoni orqali nazoratli birlashtirishni o'rganish.

**Foydalanilgan dasturiy vositalar:**  
- Jira Cloud (Scrum loyiha va Sprint boshqaruvi)
- Git (`git version 2.56.1.windows.1`), GitHub va GitHub Desktop
- Matn muharriri (VS Code) va terminal (PowerShell)

---

## 2. Amaliy ish uchun boshlang'ich vaziyat

«Avtoservis boshqaruv tizimi»ning birinchi sprinti (`ABT Sprint 1`) doirasida asosiy poydevor modullari: xodimlar tizimga kirishi va rollarga ajratish (`Login` — `ABT-7`), mijoz va avtomobil bazasi (`ABT-1`), buyurtma-naryad ochish (`ABT-2`) va usta tomonidan statusni yangilash (`ABT-4`) vazifalari tanlab olindi.

---

## 3. Amaliyotni bajarish bosqichlari (1–10-qadamlar)

1. **Jira'da Scrum loyiha ochish:** Loyiha nomi — *Avtoservis boshqaruv tizimi*, loyiha kaliti — **`ABT`**.
2. **Backlogga 8 ta Issue kiritish:** L2 da tuzilgan `US-01`–`US-08` story'lari `ABT-1`–`ABT-8` sifatida `Priority` va `Story Point` qiymatlari bilan kiritildi (`docs/sprint-1.md`).
3. **«Sprint 1» ni yaratish:** 2 haftalik muddat (`09.12.2026 — 23.12.2026`) va **Sprint Goal**: *«Avtoservis tizimining asosiy kirish (`Login`), mijoz/avtomobil ro'yxatga olish va ta'mirlash buyurtmasi oqimini ishga tushirish»* belgilandi.
4. **Sprint 1 ga 4 ta Issue tanlash (11 SP):** `ABT-7` (3 SP), `ABT-1` (3 SP), `ABT-2` (3 SP), `ABT-4` (2 SP) tanlab olindi va sprint boshlandi.
5. **Statuslarni yurgizish:** Jira Sprint Board'da vazifalar `To Do → In Progress → Done` bosqichlaridan o'tkazildi (`ABT-7` `feature/login` branchi orqali amalga oshirildi).
6. **Git branch yaratish:** `git switch -c feature/login` buyrug'i bilan yangi branch ochildi (`be5df83` commitidan).
7. **Branchda o'zgarishlar va 2 ta commit:** `docs/auth-module.md` (`e5f1f47`) va `docs/login-checklist.md` (`16c7596`) fayllari bo'yicha 2 ta mazmunli commit qilindi.
8. **`main` dan yangilanish va Merge Conflict mashqi:** `main` branchda `docs/auth-module.md` dagi holat satri yangilandi (`5cfdc33`), so'ng `feature/login` ga qaytib `git merge main` bajarilganda haqiqiy **Merge Conflict** yuzaga keldi; konflikt qo'lda hal qilinib `11bfa03` commiti bilan birlashtirildi.
9. **Pull Request va Review:** GitHub'da `feature/login → main` yo'nalishida Pull Request yaratilib, tavsifda `ABT-7` va GitHub `#1` ko'rsatildi; review izohi qoldirilgach PR `main` ga merge qilindi.
10. **Moslikni tekshirish:** Pull Request merge bo'lgach `ABT-7` va `#1` holatlari `Done` / yopilgan holatiga moslashtirildi.

---

## 4. Mustaqil bajariladigan topshiriqlar (10 ta)

### 1–2-topshiriqlar. Jira'da Scrum loyiha (`ABT`) va 8 ta Issue'dan iborat Backlog

| Jira Key | GitHub | Issue nomi | Priority | Story Point | Status | Sprint |
|---|---|---|---|---|---|---|
| `ABT-1` | `#2` | Mijoz va avtomobilni ro'yxatga olish (`US-01`) | High | 3 SP | In Progress | Sprint 1 |
| `ABT-2` | `#3` | Ta'mirlash buyurtma-naryadini ochish (`US-02`) | High | 3 SP | To Do | Sprint 1 |
| `ABT-3` | `#5` | To'lov qabul qilish va chek chiqarish (`US-03`) | High | 5 SP | To Do | Backlog |
| `ABT-4` | `#3` | Usta buyurtma statusini yangilashi (`US-04`) | High | 2 SP | To Do | Sprint 1 |
| `ABT-5` | `#4` | Ehtiyot qism biriktirish va qoldiq kamayishi (`US-05`) | Highest | 8 SP | To Do | Backlog |
| `ABT-6` | `#4` | Ombor kirimi va minimal qoldiq nazorati (`US-06`) | Medium | 5 SP | To Do | Backlog |
| `ABT-7` | `#1` | Login sahifasi va rollar boshqaruvi (`US-07`) | Highest | 3 SP | Done | Sprint 1 |
| `ABT-8` | `#5` | Kunlik/oylik moliyaviy hisobotlar (`US-08`) | Low | 5 SP | To Do | Backlog |

### 3–4-topshiriqlar. Ikki haftalik Sprint 1, Sprint Goal va 3 ta kutilgan natija
- **Sprint nomi:** `ABT Sprint 1` (Davomiyligi: 2 hafta — `09.12.2026` dan `23.12.2026` gacha).
- **Sprint Goal:** *«Avtoservis tizimining asosiy kirish (`Login`), mijoz/avtomobil ro'yxatga olish va ta'mirlash buyurtmasi oqimini ishga tushirish.»*
- **3 ta kutilgan natija:**
  1. Xodimlar (`Admin`, `Qabul menejeri`, `Usta`, `Omborchi`) tizimga xavfsiz login qila oladi va rolga mos bo'limlarga kiradi (`ABT-7`);
  2. Qabul menejeri yangi mijoz va avtomobilni bazaga kiritib (`ABT-1`), ta'mirlash buyurtma-naryadini ochadi (`ABT-2`);
  3. Usta o'ziga biriktirilgan buyurtmalar ro'yxatini ko'rib, statusni `Kutilmoqda → Jarayonda → Tayyor` holatiga o'tkaza oladi (`ABT-4`).

### 5-topshiriq. Sprintga Issue tanlash sababini asoslash
1. **Texnik bog'liqlik:** Autentifikatsiya (`ABT-7`) va mijoz/avtomobil bazasi (`ABT-1`) tayyor bo'lmasdan turib, ehtiyot qismlar (`ABT-5`) va to'lovlar (`ABT-3`) modullarini ishlatib bo'lmaydi.
2. **Sprint sig'imi (Velocity):** 2 haftalik birinchi sprint uchun tanlangan 4 ta issue jami **11 SP** (`3 + 3 + 3 + 2`) ni tashkil qiladi — bu o'quv jamoasi uchun optimal va bajarilishi kafolatlangan hajm.

### 6–7-topshiriqlar. `feature/login` branchi va 2 ta commit
Lokal va masofaviy repozitoriyda `feature/login` branchi yaratilib, unda 2 ta alohida commit amalga oshirildi:
```bash
git switch -c feature/login
git add docs/auth-module.md
git commit -m "ABT-7: add login form and role validation details"       # e5f1f47
git add docs/login-checklist.md
git commit -m "ABT-7: add login acceptance checklist"                  # 16c7596
```

### 8-topshiriq. `main` branchdan yangilanish olib Merge Conflict mashq qilish
`main` branchda `docs/auth-module.md` faylining `- **Holat:**` qatori o'zgartirildi (`5cfdc33`), so'ng `feature/login` branchiga qaytib `git merge main` bajarilganda quyidagi konflikt yuzaga keldi:
```text
Auto-merging docs/auth-module.md
CONFLICT (content): Merge conflict in docs/auth-module.md
Automatic merge failed; fix conflicts and then commit the result.
```
Fayl ichidagi konflikt belgilari:
```text
<<<<<<< HEAD
- **Holat:** In Progress (`feature/login` branchi — `ABT-7`)
=======
- **Holat:** Updated on main (Sprint 1 kickoff)
>>>>>>> main
```
Konflikt tahlil qilinib, ikkala tomonning dolzarb ma'lumotlari saqlangan holda hal etildi (`- **Holat:** Ready for Review (feature/login — ABT-7, main bilan birlashtirildi)`), so'ng commit qilindi:
```bash
git add docs/auth-module.md
git commit -m "ABT-7: resolve merge conflict from main in feature/login"  # 11bfa03
```

### 9-topshiriq. Pull Request ochish va Review izohi
- **PR havolasi:** https://github.com/palatakadastr58-crypto/avtoservis-boshqaruv-tizimi/pull/6
- **PR sarlavhasi:** `ABT-7: Add login module specification and checklist (#1)`
- **Yo'nalish:** `feature/login` → `main` (Merge commiti: `639e63f`, Issue `#1` avtomatik yopildi)
- **PR tavsifi:** `Jira: ABT-7`, `Closes #1`. Login formasi, 4 ta rol bo'yicha ruxsatlar (`403 Forbidden`) va Acceptance Criteria ro'yxati kiritildi.
- **Review izohi:** *«Review: Login validatsiyasi va 403 xato qaytarish shartlari aniq yozilgan; conflict to'g'ri hal qilingan, merge qilishga tayyor (LGTM).»*

### 10-topshiriq. PR merge, Sprint Board va Git tarixi
Git branch va PR merge tarixi (`git log --graph --oneline --decorate`):
```text
*   639e63f (HEAD -> main, origin/main) Merge pull request #6 from palatakadastr58-crypto/feature/login
|\  
| *   11bfa03 (origin/feature/login, feature/login) ABT-7: resolve merge conflict from main in feature/login
| |\  
| * | 16c7596 ABT-7: add login acceptance checklist
| * | e5f1f47 ABT-7: add login form and role validation details
* | | b20b75b Add L3 Scrum Sprint 1, branch conflict, and PR laboratory report (MD & DOCX)
| |/  
|/|   
* | 5cfdc33 ABT: update auth-module status on main
|/  
* be5df83 ABT: add Sprint 1 plan and initial auth module draft on main
```

> *Skrinshotlar (topshirishda ilova qilinadi):*  
> - `[Skrinshot 1: Jira Scrum Board (ABT Sprint 1: To Do / In Progress / Done)]`  
> - `[Skrinshot 2: GitHub Pull Request (feature/login -> main) va Review izohi]`  
> - `[Skrinshot 3: GitHub Commits / Network grafigi]`

---

## 5. Nazorat savollariga javoblar

**1. Product backlog va sprint backlog nima bilan farqlanadi?**  
**Product backlog** — mahsulot uchun kerakli barcha rejalashtirilgan ishlar, g'oyalar va talablarning umumiy ustuvorlashtirilgan ro'yxatidir (`ABT-1`–`ABT-8`). **Sprint backlog** esa Product backlog'dan joriy bitta sprint (`Sprint 1`) davomida bajarish uchun tanlab olingan aniq vazifalar to'plamidir (`ABT-7`, `ABT-1`, `ABT-2`, `ABT-4`).

**2. Sprint goal nima uchun kerak?**  
**Sprint goal** sprint davomida jamoa birgalikda erishishi kerak bo'lgan asosiy biznes maqsadni belgilaydi. U alohida vazifalarni yagona yo'nalishga bog'laydi va sprint davomida ustuvor qarorlar qabul qilishga yordam beradi.

**3. Branch va commit qanday bog'langan?**  
**Commit** — loyiha fayllarining ma'lum bir vaqtdagi o'zgarishlar surati (snapshot). **Branch** esa commitlar zanjiriga yo'naltirilgan ko'rsatkich (pointer) bo'lib, `main` tarmog'iga ta'sir qilmasdan alohida yo'nalishda (`feature/login`) yangi commitlar yaratish imkonini beradi.

**4. PR review’da nimalar tekshiriladi?**  
Pull Request review jarayonida kod/hujjat sifati, **Acceptance Criteria** bajarilganligi, xavfsizlik va chetki holatlar (`edge case`), nomlash va formatlash qoidalari, testlardan o'tganligi hamda `main` bilan konflikt yo'qligi tekshiriladi.

**5. Merge conflict qachon yuzaga keladi?**  
Merge conflict ikki xil branchda (masalan, `main` va `feature/login`) **bitta faylning aynan bir xil qatorlari** turlicha o'zgartirilganda va Git ularni avtomatik birlashtira olmaganda yuzaga keladi.

---

## 6. Xulosa

Ushbu L3 laboratoriya mashg'ulotida «Avtoservis boshqaruv tizimi» loyihasi uchun **Jira Scrum (`ABT`)** backlogi, 2 haftalik **Sprint 1** rejasi (`docs/sprint-1.md`) hamda Git’da `feature/login` branchi va Pull Request ish jarayoni amalda bajarildi. Amaliyot davomida `main` (`5cfdc33`) va `feature/login` (`e5f1f47`) branchlarida `docs/auth-module.md` faylining bir xil satri o'zgargani sababli haqiqiy merge conflict (`CONFLICT (content)`) yuzaga keldi; konflikt markerlari (`<<<<<<< HEAD`, `=======`, `>>>>>>> main`) tahlil qilinib, ikkala tomonning o'zgarishlari to'g'ri birlashtirildi va `11bfa03` commiti bilan hal qilindi.
