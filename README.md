# 🚗 Auto.uz Bozor — Premium Transport Vositalari Savdosi Platformasi

> Ikkilamchi bozorda transport vositalarini sotish, sotib olish va kelib tushgan xarid arizalarini boshqarish uchun mo'ljallangan, zamonaviy va yuqori darajada optimallashtirilgan o'zbek tilidagi premium raqamli platforma.

Loyiha to'liqligicha **100% tayyor va ishchi holatda** bo'lib, eng so'nggi veb-dizayn tendensiyalari (Dark/Light mode, Glassmorphism effekti, silliq animatsiyalar) asosida ishlab chiqilgan.

---

## 🛠️ Texnologiyalar va Kutubxonalar (Tech Stack)

Loyihaning barqaror va tezkor ishlashini ta'minlash uchun quyidagi texnologiyalar qo'llanilgan:

| Qism | Texnologiya / Kutubxona | Tavsif |
| :--- | :--- | :--- |
| **Backend** | [Django v5.x](https://www.djangoproject.com/) | Kuchli va xavfsiz Python veb freymvorki |
| **Ma'lumotlar Bazasi** | SQLite | Rivojlantirish va yengil ishlash uchun lokal baza |
| **Frontend** | HTML5, Vanilla CSS3, Vanilla JS | Hech qanday og'ir CSS freymvorklarsiz (Tailwind-siz) tezkor va moslashuvchan interfeys |
| **Shriftlar** | Google Fonts (`Outfit` va `Inter`) | Chiroyli va premium matn dizayni |
| **Ikonkalar** | FontAwesome v6 (CDN) | Zamonaviy va vizual elementlar |

---

## 🌟 Tizimning Asosiy Imkoniyatlari (Key Features)

### 1. 🎨 Premium va Dinamik Interfeys (UI/UX)
- **Dark / Light Mode Toggle:** Tizim rang rejimini o'zgartirish tizimi (tanlov foydalanuvchining `localStorage` xotirasida saqlanadi).
- **Glassmorphism & Neon Effect:** Silliq hover effektlari, oynasimon shaffof kartalar va neon chiroqlardan ilhomlangan faol elementlar.
- **Tabiiy va Premium Orqa Fon:** Sun'iy intellekt ta'siridan xoli, haqiqiy hashamatli avtomobil tasvirlangan yuqori sifatli qahramon banneri (`hero_bg.png`).

### 2. 🔍 Aqlli Qidiruv va Filtrlash Tizimi
- Kategoriya, brend, model, narx oralig'i, ishlab chiqarilgan yili, yurgan masofasi, yoqilg'i turi, uzatmalar qutisi va hududlar bo'yicha mukammal filtrlar.
- **Kaskadli Model Tanlash (Dynamic Cascade Select):** E'lon yaratishda yoki qidirishda brend tanlanganda, faqat shu brendga tegishli modellar avtomatik yuklanadi (masalan: Chevrolet tanlansa faqat Cobalt, Gentra va h.k.).

### 3. 💳 Integratsiyalashgan Xarid Tizimi ("Sotib olish" Modali)
- Har bir avtomobil tafsilotlari sahifasida premium neon dizayndagi **"Sotib olish"** tugmasi mavjud.
- Xaridor o'z ismi, telefon raqami va to'lov usulini (*Naqd pul*, *Avtokredit*, *Bo'lib to'lash*) tanlab, to'g'ridan-to'g'ri loyiha egasiga ariza yuborishi mumkin.

### 4. 📊 Admin va Foydalanuvchi Kabineti (Dashboard)
- Loyiha egasi — **Azimov Izzatillo** uchun maxsus yopiq kabinet.
- Panelda jami faol e'lonlar, xaridorlar murojaatlari va arizalar soni bo'yicha real-vaqt statistikasi ko'rinadi.
- Kelib tushgan arizalar `[XARID ARIZASI]` belgisi bilan ajratilib turadi va ularni "Bajarildi" holatiga o'tkazish imkoniyati bor.

### 5. ⚡ Avtomatik Ishga Tushish va Sozlanish (Zero-Configuration Run)
- Loyiha birinchi marta ishga tushirilganda Django migratsiyalarini avtomatik bajaradi.
- Boshlang'ich baza sifatida **10 ta GM (Chevrolet) avtomobili**ni barcha xususiyatlari va mos keluvchi rasmlari bilan avtomatik yuklaydi (Seed data).
- Media papkadagi ortiqcha va eskirgan vaqtinchalik rasmlarni tozalab, faqat kerakli fayllarni saqlab qoladi.

---

## 🚘 Tizimdagi Mavjud GM Avtomobillari

Baza ishga tushganda avtomatik ravishda O'zbekiston bozoridagi eng xaridorgir va rasmlari 100% mos bo'lgan quyidagi avtomobillar yuklanadi:

| # | Avtomobil Modeli | Yili | Rangi | Uzatmalar Qutisi | Yoqilg'i turi |
| :-: | :--- | :-: | :--- | :--- | :--- |
| 1 | **Chevrolet Cobalt** | 2023 | To'q kulrang | Avtomat | Benzin |
| 2 | **Chevrolet Gentra** | 2022 | Oq | Mexanika | Metan Gaz |
| 3 | **Chevrolet Spark** | 2021 | Kumushrang | Avtomat | Benzin |
| 4 | **Chevrolet Nexia 3** | 2022 | Oq | Avtomat | Benzin |
| 5 | **Chevrolet Damas** | 2023 | Oq | Mexanika | Metan Gaz |
| 6 | **Chevrolet Labo** | 2023 | Oq | Mexanika | Benzin |
| 7 | **Chevrolet Tracker** | 2023 | To'q kulrang | Avtomat | Benzin |
| 8 | **Chevrolet Malibu** | 2022 | Qora | Avtomat | Benzin |
| 9 | **Chevrolet Captiva** | 2018 | Oq | Avtomat | Benzin |
| 10 | **Chevrolet Onyx** | 2023 | Ko'k | Avtomat | Benzin |

---

## 🚀 Loyihani O'rnatish va Ishga Tushirish

Loyihani lokal kompyuteringizda ishga tushirish uchun quyidagi qadamlarni ketma-ketlikda bajaring:

### 1. Loyihani yuklab olish va papkaga kirish
```bash
git clone https://github.com/jabborqulovjaloliddin9-hub/Auto.uz_bozor.git
cd Auto.uz_bozor
```

### 2. Virtual muhitni sozlash (Tavsiya etiladi)
Windows tizimida Powershell yoki CMD orqali:
```powershell
# Virtual muhit yaratish
py -m venv .venv

# Virtual muhitni faollashtirish
.venv\Scripts\activate
```

### 3. Kutubxonalarni o'rnatish
Kutubxonalarni o'rnatish uchun quyidagi buyruqni bering:
```bash
pip install -r requirements.txt
```

### 4. Serverni ishga tushirish
Hech qanday ma'lumotlar bazasini yaratish (`migrate`) yoki ma'lumot yuklash (`seed_data`) buyruqlarini bajarishingiz shart emas. Loyiha ishga tushish jarayonida hammasini o'zi hal qiladi:
```bash
py manage.py runserver
```

### 5. Tizimga kirish
Brauzeringizda quyidagi havolani oching:
👉 **[http://127.0.0.1:8000/](http://127.0.0.1:8000/)**

---

## 👥 Loyiha Egasining Ma'lumotlari

- **Loyiha Egasi:** Azimov Izzatillo
- **Aloqa Telefoni:** `+998 91 790 29 27` (Tizimda barcha avtomobillar uchun standart aloqa raqami etib o'rnatilgan)
- **Loyiha Holati:** 100% Ishchi & Premium UI/UX

---

*Loyiha eng zamonaviy veb standartlar va professional kodlash qoidalari asosida yaratilgan. Agar sizga tizim bo'yicha yordam kerak bo'lsa, loyiha egasi bilan bog'lanishingiz mumkin.*
