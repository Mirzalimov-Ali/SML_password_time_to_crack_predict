# 🖼️ Visuals Folder

`visuals/` folderida loyiha davomida yasalgan **grafiklar va vizualizationlar** saqlanadi.  
Bu grafiklar **password xususiyatlari** va **time_to_crack** orasidagi bog‘lanishni tushunishga yordam beradi.

---

## 📊 Grafiklar ro‘yxati

### 1. `TimeToCrack_distribution.png`
- `time_to_crack` ning umumiy taqsimoti (histogram + KDE)  
- Maxsus: y-o‘qi 100,000 gacha cheklangan.

---

### 2. `TimeToCrack_log_distribution.png`
- `log1p(time_to_crack)` taqsimoti  
- Skewed distribution larni tekislash uchun log transform qo‘llangan.

---

### 3. `TimeToCrack_vs_UpperCount.png`
- Passworddagi **uppercase harflar soni** va `time_to_crack` bog‘liqligi  
- Uppercase harflar ko‘pligi bilan vaqt qanday o‘zgarishini ko‘rsatadi.

---

### 4. `TimeToCrack_vs_LowerCount.png`
- Passworddagi **lowercase harflar soni** va `time_to_crack` bog‘liqligi.

---

### 5. `TimeToCrack_vs_DigitCount.png`
- Passworddagi **raqamlar soni** va `time_to_crack` bog‘liqligi.

---

### 6. `TimeToCrack_vs_SymbolCount.png`
- Passworddagi **maxsus belgilar soni** va `time_to_crack` bog‘liqligi.

---

### 7. `TimeToCrack_vs_VowelCount.png`
- Passworddagi **unli harflar soni** va `time_to_crack` bog‘liqligi.

---

### 8. `Correlation_Heatmap.png`
- Numeric feature lar o‘rtasidagi **korrelyatsiya**  
- `time_to_crack` va boshqa feature lar qanday bog‘langanini ko‘rsatadi.

---

### 9. `Average_TimeToCrack_by_Length.png`
- Password uzunligi (`length`) va o‘rtacha `time_to_crack` bog‘liqligi  
- Uzoqroq passwordlar odatda qancha vaqt talab qilinishini ko‘rsatadi.

---

### 10. `TimeToCrack_vs_TotalCharCount.png`
- Passworddagi **barcha belgilarning umumiy soni** vs `time_to_crack`  
- Rang bilan `has_symbol` xususiyati aks ettirilgan.

---

### 11. `Feature_Correlation_with_TimeToCrack.png`
- Har bir feature ning `time_to_crack` bilan **korrelyatsiya koeffitsienti**  
- Qaysi featurelar eng kuchli ta’sir ko‘rsatishini vizual tarzda ko‘rsatadi.