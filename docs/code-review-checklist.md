# Pull Request Code Review Checklist

Loyiha: **Avtoservis boshqaruv tizimi** (`palatakadastr58-crypto/avtoservis-boshqaruv-tizimi`)

## 1. Mantiq va aniqlik
- [ ] Buyurtma summasi, ehtiyot qismlar qoldig'i va to'lov holati hisob-kitoblari to'g'ri ishlaydi.
- [ ] Chegara holatlari (`0`, teng qiymat `<=`, manfiy sonlar) tekshirilgan.

## 2. Kirish ma'lumotlari (Input Validation) va Xavfsizlik
- [ ] Noto'g'ri tiplar (`str`, `None`, `bool` `True`/`False`) rad etiladi (`not isinstance(..., bool)`).
- [ ] Kodda maxfiy kalitlar, parollar yoki tokenlar yo'q (faqat `.env` / GitHub Secrets).

## 3. Test qamrovi (Unit Tests & CI)
- [ ] Yangi funksiyalar uchun kamida 5 ta `pytest` unit-testi yozilgan.
- [ ] GitHub Actions (`Python CI`) barcha testlarni **yashil (Passed)** holatda yakunlagan.

## 4. O'qilish va nomlash standartlari
- [ ] Funksiya va o'zgaruvchi nomlari tushunarli (`snake_case`).
- [ ] Har bir funksiya qisqa docstring bilan izohlangan va ortiqcha takroriy kod yo'q.
