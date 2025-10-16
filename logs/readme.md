## 🧾 Logs 

Projectda har bir bosqich uchun alohida log filelar yasalgan. Bu loglar datalar oqimini kuzatish, xatoliklarni aniqlash va jarayonlarni tahlil qilishda yordam beradi. 

---

### 📂 `data_loader.log`

- Raw datasetni (`passwords_list_1.csv` ~ `passwords_list_10.csv`) yuklab olish, merge qilish va yakuniy `merged_dataset.csv` fileni yasash jarayonlarini qayd etadi.

---

### ⚙️ `preprocessing.log`

- Fill missing values, scaling va transformation bosqichlarini kuzatadi.

---

### 🧩 `feature_engineering.log`

- Feature yasash jarayonlarini qayd etadi.

---

### 🤖 `model_training.log`

- Model training, baholash va natijalarni taqqoslash jarayonini yozadi. Har bir regressorni baholash natijasi loglanadi.
