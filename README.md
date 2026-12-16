# Analiza jakości i geometrii warstwy działek (GeoPackage)

Skrypt w języku Python wykorzystujący biblioteki **GeoPandas** oraz **pandas** do wczytywania warstwy `dzialki` z pliku GeoPackage (`.gpkg`), weryfikacji poprawności geometrii oraz wyznaczania podstawowych metryk geometrycznych i statystyk opisowych.

## Funkcjonalności

Skrypt realizuje przetwarzanie w pięciu krokach:

1. **Wczytanie danych (`load_data`)** – sprawdza istnienie pliku pod wskazaną ścieżką i wczytuje warstwę `dzialki` jako obiekt `GeoDataFrame`.
2. **Podsumowanie warstwy (`save_layer_info`)** – zapisuje do pliku `layer_info.txt`:
   - liczbę rekordów (działek),
   - rozkład typów geometrii,
   - układ odniesienia przestrzennego (`CRS`),
   - listę kolumn atrybutowych.
3. **Kontrola jakości danych (`assess_quality`)** – zapisuje do pliku `data_quality.txt`:
   - liczbę działek,
   - liczbę brakujących (`NaN`) oraz pustych (`is_empty`) geometrii,
   - liczbę nieprawidłowych geometrii (`~is_valid`),
   - liczbę duplikatów w kolumnie `id_dzialki`.
4. **Obliczenie parametrów geometrycznych (`calculate_metrics`)** – dodaje do tabeli atrybutów:
   - `powierzchnia_ha` – powierzchnia w hektarach (`area / 10000`),
   - `dl_granic_m` – długość granic w metrach (`length`).
5. **Statystyki opisowe (`save_statistics`)** – zapisuje do pliku `data_statistics.txt` wynik `describe()` dla kolumn `powierzchnia_ha` i `dl_granic_m`, sformatowany do dwóch miejsc po przecinku.

## Wymagania i konfiguracja środowiska

Projekt wykorzystuje dedykowane środowisko **Conda** (`lublin_dzialki`).

### 1. Utworzenie środowiska z pliku `environment.yml`

```bash
conda env create -f environment.yml
```

### 2. Aktywacja środowiska

```bash
conda activate lublin_dzialki
```

## Uruchomienie

Skrypt przyjmuje jeden wymagany argument: ścieżkę do pliku `.gpkg`.

```bash
python main.py sciezka/do/pliku.gpkg
```

Przykład:

```bash
python main.py data\0617\0617.gpkg
```

Pomoc dotycząca argumentów:

```bash
python main.py --help
```

## Wyniki

Pliki wynikowe zapisywane są w folderze `output/` (tworzonym automatycznie obok `main.py`):

| Plik | Zawartość |
|------|-----------|
| `layer_info.txt` | liczba działek, typy geometrii, CRS, kolumny |
| `data_quality.txt` | podsumowanie jakości danych |
| `data_statistics.txt` | statystyki powierzchni i długości granic |

## Założenia i ograniczenia

- Plik GeoPackage musi zawierać warstwę o nazwie `dzialki`
