import geopandas as gpd
import pandas as pd

from pathlib import Path

#Wczytanie danych
def load_data(path):
    file_path = Path(path)

    if not file_path.exists():
        raise FileNotFoundError(f"Nie znaleziono pliku pod ścieżką: {file_path}")
  
    try:
        parcels = gpd.read_file(file_path, layer="dzialki")
        return parcels
    except Exception as e:
        raise ValueError(
        f"Nie udało się wczytać warstwy 'dzialki' z pliku {file_path.name}."
        f" Szczegóły: {e}"
    )
     
   

#Informacje na temat warstwy
def save_layer_info(parcels):
    with open("layer_info.txt", "w", encoding="utf-8") as layer_info_file:
        print("\nPARCELS", file=layer_info_file)
        print("Liczba działek:", len(parcels), file=layer_info_file)
        print("Typ geometrii:", parcels.geom_type.value_counts(), file=layer_info_file)
        print("CRS:", parcels.crs, file=layer_info_file)
        print("Atrybuty:", ', '.join(parcels.columns), file=layer_info_file)
    print("Utworzono plik layer_info.txt zawierający informacje na temat warstwy")


#Informacje na temat jakości danych
def assess_quality(parcels):
    with open("data_quality.txt", "w", encoding="utf-8") as layer_quality:
        quality = pd.Series({
            "Liczba działek": len(parcels),
            "Brakujące geometrie": parcels.geometry.isna().sum(),
            "Puste geometrie": parcels.geometry.is_empty.sum(),
            "Nieprawidłowe geometrie": (~parcels.geometry.is_valid).sum(),
            "Działki o zduplikowanych ID": parcels["id_dzialki"].duplicated().sum()
        })

        print(quality, file=layer_quality)
    print("Utworzono plik data_quality.txt zawierający informacje na temat jakości danych")

#Obliczenie parametrów geometrycznych
def calculate_metrics(parcels):
    parcels["powierzchnia_ha"] = parcels.geometry.area/10000
    parcels["dl_granic_m"] = parcels.geometry.length
    print("Obliczono powierzchnię i długość") 

#Statystki powierzchni i długości
def save_statistics(parcels):
    pd.options.display.float_format = '{:,.2f}'.format
    with open("data_statistics.txt", "w", encoding="utf-8") as layer_stat:
        print(parcels[ ["powierzchnia_ha", "dl_granic_m"]].describe(), file=layer_stat)
    print("Utworzono data_statistics.txt zawierający statystyki")


def main():
    data_path = "D:/doPortfolio/Lublin_dzialki/data/0617/0617.gpkg"
    parcels_layer= load_data(data_path)
    save_layer_info(parcels_layer)
    assess_quality(parcels_layer)
    calculate_metrics(parcels_layer)
    save_statistics(parcels_layer)

if __name__ == "__main__":
  main()