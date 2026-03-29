from sklearn.model_selection import train_test_split
import pandas as pd
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import Lasso,Ridge

# Załaduj dane z sezonu 2023/2024 (pełne dane)
file_path = 'Ekstraklasa_stare_sezony.xlsx'
dane = pd.read_excel(file_path, sheet_name="Arkusz1")
file_path2 = 'sezon_2024_2025.xlsx'
# Wybór danych
dane = dane.iloc[:55]  # Pobranie pierwszych 18 drużyn (cały sezon 2023/2024)
features = dane[[ "Wygrane", "Remisy", "Przegrane", "Gole_zdobyte", "Gole_stracone", "Bilans_goli","Posiadanie_pilki"]]
target = dane["Lp"]  # Miejsce w tabeli

features.loc[:,'Posiadanie_pilki'] = features['Posiadanie_pilki']/100
print(features)


print(type(dane['Posiadanie_pilki']))
scaler = StandardScaler()
features_scaled = scaler.fit_transform(features)

#print(type(dane['Strzaly_celne_na_mecz']))
# Podział na dane treningowe
X_train, X_test, y_train, y_test = train_test_split(features, target, test_size=0.2, random_state=42)

# Trenowanie modelu drzewa decyzyjnego
ridge = Ridge(alpha=100)
ridge.fit(X_train, y_train)


feature_weights = pd.DataFrame({
    'Cecha': features.columns,
    'Waga': ridge.coef_
})

# Posortowanie cech po ich wagach (od największej wagi do najmniejszej)
feature_weights_sorted = feature_weights.sort_values(by='Waga', ascending=False)

print(feature_weights_sorted)
# Prognozowanie wyników po połowie sezonu 2024/2025
# Załaduj dane dla sezonu 2024/2025 (dane do połowy sezonu)
dane_2024_2025 = pd.read_excel(file_path2, sheet_name="Sheet1")
dane_2024_2025 = dane_2024_2025.iloc[:18]

# Użycie tych danych do prognozowania
features_2024_2025 = dane_2024_2025[["Wygrane", "Remisy", "Przegrane", "Gole_zdobyte", "Gole_stracone", "Bilans_goli","Posiadanie_pilki"]]
#features_2024_2025.loc[:,'Posiadanie_pilki'] = features_2024_2025['Posiadanie_pilki']/100
predictions_2024_2025 = ridge.predict(features_2024_2025)

# Wyświetlanie przewidywanych miejsc w tabeli na koniec sezonu 2024/2025
print("\nPrzewidywane miejsca w tabeli dla sezonu 2024/2025:")
print(predictions_2024_2025)
print("Aktuane miejsca w tabeli dla seoznu 2024/2025")
print(list(dane_2024_2025['Lp']))
