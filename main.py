import argparse

import geopandas as gpd
import pandas as pd

from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
OUTPUT_DIR = BASE_DIR / "output"



#Wczytanie danych
def load_data(path):
    file_path = Path(path)

    if not file_path.exists():
        raise FileNotFoundError(f"No file found at the path: {file_path}")
  
    try:
        parcels = gpd.read_file(file_path, layer="dzialki")
        return parcels
    except Exception as e:
        raise ValueError(
        f"Failed to load the 'dzialki' layer from the file {file_path.name}."
        f" Details: {e}"
    )
     
   

#Information about the layer
def save_layer_info(parcels):
    with open(OUTPUT_DIR /"layer_info.txt", "w", encoding="utf-8") as layer_info_file:
        print("\nPARCELS", file=layer_info_file)
        print("Number of parcels:", len(parcels), file=layer_info_file)
        print("Geometry type:", parcels.geom_type.value_counts(), file=layer_info_file)
        print("CRS:", parcels.crs, file=layer_info_file)
        print("Columns:",', '.join(parcels.columns), file=layer_info_file)
    print("A file named layer_info.txt has been created, containing information about the layer.")


#Information regarding data quality
def assess_quality(parcels):
    with open(OUTPUT_DIR /"data_quality.txt", "w", encoding="utf-8") as layer_quality:
        quality = pd.Series({
            "Number of parcels": len(parcels),
            "Missing geometries": parcels.geometry.isna().sum(),
            "Empty geometries": parcels.geometry.is_empty.sum(),
            "Invalid geometries": (~parcels.geometry.is_valid).sum(),
            "Duplicate parcel IDs": parcels["id_dzialki"].duplicated().sum()
        })

        print(quality, file=layer_quality)
    print("A file named data_quality.txt has been created, containing information about data quality.")

#Calculation of geometric parameters
def calculate_metrics(parcels):
    parcels["powierzchnia_ha"] = parcels.geometry.area/10000
    parcels["dl_granic_m"] = parcels.geometry.length
    print("The area and length have been calculated.") 

#Surface area and length statistics
def save_statistics(parcels):
    pd.options.display.float_format = '{:,.2f}'.format
    with open(OUTPUT_DIR / "data_statistics.txt", "w", encoding="utf-8") as layer_stat:
        print(parcels[ ["powierzchnia_ha", "dl_granic_m"]].describe(), file=layer_stat)
    print("Created data_statistics.txt containing statistics")

def parse_args():
    parser = argparse.ArgumentParser(description="Analysis of land parcels from a GPKG file")
    parser.add_argument("input", type=Path, help="Path to .gpkg file")
    return parser.parse_args()

def main():
    args = parse_args()
    OUTPUT_DIR.mkdir(exist_ok=True)
    
    parcels_layer= load_data(args.input)
    save_layer_info(parcels_layer)
    assess_quality(parcels_layer)
    calculate_metrics(parcels_layer)
    save_statistics(parcels_layer)

if __name__ == "__main__":
  main()