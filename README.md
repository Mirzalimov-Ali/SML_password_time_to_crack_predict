# How many is your password strong?

## 🌟 Misol

-   Masalan, Ukraina millitary databasening passwordini "1234" qilib quyilgan, keyin oddiy hackerlar esa uni deyarli **0 socond**da buzib tashlashgan.
-   Bu voqea oddiy passwordlar qancha xavfli ekanini ochiq kursatadi. Va bu kabi voqealar juda ko'p!
-   Sizning passwordingiz ham siz uylaganchalik kuchli bulmasligi mumkin!!

## 🧾 Projectning asosiy maqsadi

-   Bu project passwordlarni **qanchalik tez buzilishi** (`time_to_crack`) ni predict qilishga qaratilgan.
-   Maqsad — foydalanuvchilarga va tizimlarga va kata companylarga xavfsiz password tanlashda yordam berish.

*   **Type:** regression
*   **Target:** `time_to_crack` (password buzilish vaqti)
*   **Dataset size:** 100.000 

---

## 📥 Data Extraction (Web scraping)

-   **Source:**: https://lucidar.me/en/security/list-of-100000-most-common-passwords/

-   **What was done:** Ushbu sitedan 100,000 ta passwordni web scraping orqali oldim va DataFrame (id, password) sifatida saqladim.

*   🔍 Websitedagi `.txt` fileni topib, undagi 100,000 ta passwordni web‑scraping orqali olib keldim.
*   🆔 Har bir passwordga ketma‑ket `id` berdim (1 → 100000).
*   ⚙️ `CrackTimeCalculator` yordamida har bir password uchun **time_to_crack** ni hisobladim va katta ruyxatni **10 ta** filega bulib saqladim (har bir fileda 10,000 ta data).

---

## 🔧 Feature engineering — Overview (table)

```
| Feature name     | Type        |                                   Description                                           |
---------------------------------------------------------------------------------------------------------------------------|
| `length`         | numerical   | Uzunroq parollar ko‘proq kombinatsiyaga ega — umumiy kuchni oshiradi.                   |
| `upper_count`    | numerical   | Katta harflar miqdori — murakkablik va alphabet hajmini oshiradi.                       |
| `lower_count`    | numerical   | Kichik harflar miqdori — umumiy belgilar tarkibini ko‘rsatadi.                          |
| `vowel_count`    | numerical   | Vowel miqdori tilga oid (dictionary-style) parollarni aniqlashda yordam beradi.         |
| `number_count`   | numerical   | Raqam ishlatilganligi va sonlar ulushi — raqamlar parol murakkabligini oshiradi.        |
| `symbol_count`   | numerical   | Maxsus belgilar (symbols) — guessing-space'ni sezilarli oshiradi.                       |
| `text_count`     | numerical   | Umumiy harf miqdori — word-like parollarni ajratishda qulay.                            |
| `has_upper`      | categorical | Tezkor filtr: katta harf bor/yo‘qligiga qarab risk bahosi oson ko‘rish.                 |
| `has_lower`      | categorical | Kichik harf bor/yo‘qligini ko‘rsatadi.                                                  |
| `has_vowel`      | categorical | Vowel borligi — tilga asoslangan parollarni filtrlash uchun.                            |
| `has_number`     | categorical | Raqam borligi — maksimal murakkablik indikatoriga qo‘shimcha.                           |
| `has_symbol`     | categorical | Symbol borligi — brute-force qiyinligini oshiradi.                                      |
| `has_text`       | categorical | Harf mavjudligi — faqat raqam yoki faqat symbol parollarini ajratadi.                   |
```

---

## ⚙️ Preprocessing (Auto Pipeline)

`Preprocessing` classi datasetni **model-ready** qilish uchun yozilgan.  

- Automatic detection: **numerical** va **categorical** features  
- Steps: fill missing values → encode categorical → scale numeric → log-transform skewed features  
- Output: **ready-to-model dataset**  
- Fully **pipeline-based** va **robust** (try/except + logging)

---