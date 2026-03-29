# ⚽ Ekstraklasa – Final Standing Prediction (Ridge Regression)

A machine learning project that predicts a team's final league position in the Polish Ekstraklasa based on historical match statistics. Built in Python using Ridge Regression.

---

## 📖 Project Overview

The model is trained on data from completed Ekstraklasa seasons (`Ekstraklasa_stare_sezony.xlsx`) and then used to predict final standings for the 2024/2025 season based on mid-season statistics (`sezon_2024_2025.xlsx`).

Created as part of the **Artificial Intelligence Fundamentals** university course.

---

## 🚀 Key Features

- 📊 **Data loading and preprocessing** from Excel files
- ⚖️ **Feature scaling** using `StandardScaler`
- 🤖 **Ridge Regression model** training (`alpha=100`)
- 📈 **Feature weight analysis** – identifying which statistics most influence final position
- 🔮 **Prediction** of final standings for the 2024/2025 season using mid-season data
- 🆚 **Comparison** of predicted vs. actual league positions

---

## 🧠 Input Features

| Feature | Description |
|---|---|
| `Wygrane` | Wins |
| `Remisy` | Draws |
| `Przegrane` | Losses |
| `Gole_zdobyte` | Goals scored |
| `Gole_stracone` | Goals conceded |
| `Bilans_goli` | Goal difference |
| `Posiadanie_pilki` | Ball possession (%) |

**Target variable:** `Lp` – final position in the league table

---

## 🛠️ Technologies Used

| Technology | Usage |
|---|---|
| Python 3 | Core logic |
| pandas | Data loading and manipulation |
| scikit-learn | Ridge Regression, StandardScaler, train/test split |
| openpyxl | Reading Excel files |

---

## 📂 Project Structure
```
/Machine_Learning
├── Projekt_ekstraklasa_SI_ridge.py   # Main script – training and prediction
├── Ekstraklasa_stare_sezony.xlsx     # Historical data (training set)
├── sezon_2024_2025.xlsx              # 2024/2025 mid-season data (prediction input)
```

---

## ▶️ How to Run

### Requirements
```bash
pip install pandas scikit-learn openpyxl
```

### Run
```bash
git clone https://github.com/PawelK123/Machine_Learning.git
cd Machine_Learning
python Projekt_ekstraklasa_SI_ridge.py
```

---


---

## 🤝 Acknowledgments

Project created as part of the Artificial Intelligence Fundamentals course. Data sourced from Ekstraklasa match statistics.

---


MIT License – free to use, modify, and learn from.
