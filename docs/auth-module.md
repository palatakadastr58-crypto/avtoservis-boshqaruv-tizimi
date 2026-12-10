# Autentifikatsiya va rollar moduli (ABT-7)

- **Loyiha:** Avtoservis boshqaruv tizimi
- **Jira Issue:** `ABT-7`
- **GitHub Issue:** `#1`
- **Holat:** Ready for Review (`feature/login` — `ABT-7`, `main` bilan birlashtirildi)

## Qisqacha tavsif
Ushbu modul xodimlarning tizimga xavfsiz kirishini (`Login`) va 4 ta rol bo'yicha ruxsatlarni ta'minlaydi.

## Kirish formasi va rol tekshiruvi
1. Foydalanuvchi `username` va `password` maydonlarini to'ldiradi;
2. Parol backend darajasida xesh bilan solishtiriladi;
3. Rollar: `Administrator`, `Qabul menejeri`, `Usta`, `Omborchi`;
4. Ruxsatsiz sahifaga kirilganda `403 Forbidden` qaytariladi.
