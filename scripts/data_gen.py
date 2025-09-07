import pandas as pd
from pathlib import Path
from typing import Union

def create_realistic_csvs(output_dir: Union[Path, str]):
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    continents = pd.DataFrame({
        "continent_id": [1, 2, 3, 4, 5, 6],
        "continent_name": ["Africa", "Asia", "Europe", "North America", "South America", "Oceania"],
        "total_area_million_km2": [30.37, 44.57, 10.18, 24.71, 17.84, 8.53],
        "num_countries": [54, 48, 44, 23, 12, 14]
    })
    continents.to_csv(output_dir / "continents.csv", index=False)

    countries = pd.DataFrame({
        "country_id": list(range(101, 131)),
        "country_name": [
            "Nigeria", "Egypt", "South Africa", "Kenya", "Ethiopia",
            "China", "India", "Japan", "South Korea", "Indonesia",
            "Germany", "France", "UK", "Italy", "Spain",
            "USA", "Canada", "Mexico", "Cuba", "Costa Rica",
            "Brazil", "Argentina", "Chile", "Colombia", "Peru",
            "Australia", "New Zealand", "Fiji", "Papua New Guinea", "Solomon Islands"
        ],
        "continent_id": [
            1, 1, 1, 1, 1,
            2, 2, 2, 2, 2,
            3, 3, 3, 3, 3,
            4, 4, 4, 4, 4,
            5, 5, 5, 5, 5,
            6, 6, 6, 6, 6
        ]
    })
    countries.to_csv(output_dir / "countries.csv", index=False)

    country_stats = pd.DataFrame({
        "country_id": list(range(101, 131)),
        "population_millions": [
            206, 104, 60, 54, 117,
            1412, 1380, 125, 51, 274,
            83, 67, 67, 60, 47,
            332, 38, 129, 11, 5,
            214, 45, 19, 51, 33,
            26, 5, 0.9, 9, 0.7
        ],
        "gdp_per_capita": [
            2000, 3600, 5090, 1840, 940,
            10500, 1900, 40100, 31900, 3870,
            46200, 39030, 41770, 31770, 27060,
            63544, 44940, 8330, 9100, 12130,
            6797, 8433, 13231, 5333, 6127,
            51680, 41550, 4882, 2613, 2258
        ],
        "life_expectancy": [
            54.7, 72.0, 64.1, 66.7, 67.3,
            76.9, 69.7, 84.6, 82.8, 71.7,
            81.3, 82.5, 81.3, 83.6, 83.6,
            78.9, 82.3, 75.1, 78.8, 80.3,
            75.9, 76.7, 80.2, 77.3, 76.7,
            83.2, 82.1, 67.4, 64.5, 73.0
        ],
        "urban_population_pct": [
            52, 43, 67, 28, 21,
            61, 35, 92, 82, 57,
            77, 81, 84, 71, 80,
            83, 82, 81, 77, 80,
            87, 92, 85, 81, 78,
            86, 87, 57, 13, 25
        ]
    })
    country_stats.to_csv(output_dir / "country_stats.csv", index=False)

    print(f"✅ Realistic CSVs created in {output_dir}")


def merge_hierarchy(data_dir: Union[Path, str], output_path: Union[Path, str]):
    data_dir = Path(data_dir)
    output_path = Path(output_path)

    continents = pd.read_csv(data_dir / "continents.csv")
    countries = pd.read_csv(data_dir / "countries.csv")
    country_stats = pd.read_csv(data_dir / "country_stats.csv")

    df = countries.merge(country_stats, on="country_id")
    df = df.merge(continents, on="continent_id")

    df['population_density'] = df['population_millions'] / (df['total_area_million_km2'] / df['num_countries'])
    df['development_index'] = (
        (df['gdp_per_capita'] / df['gdp_per_capita'].max()) * 0.4 +
        (df['life_expectancy'] / df['life_expectancy'].max()) * 0.4 +
        (df['urban_population_pct'] / 100) * 0.2
    )

    df = df.rename(columns={
        "continent_name": "continent",
        "country_name": "country",
        "population_millions": "population",
        "gdp_per_capita": "gdp",
        "life_expectancy": "life_exp",
        "urban_population_pct": "urban_pct"
    })
    df = df[[
        "continent", "country", "population", "gdp", "life_exp",
        "urban_pct", "population_density", "development_index"
    ]]

    output_path.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(output_path, index=False)
    print(f"✅ Hierarchy merged and saved to {output_path}")


if __name__ == "__main__":
    script_dir = Path(__file__).parent
    data_dir = script_dir.parent / 'data'
    output_dir = script_dir.parent / 'outputs'
    
    # Ensure directories exist
    data_dir.mkdir(parents=True, exist_ok=True)
    output_dir.mkdir(parents=True, exist_ok=True)
    
    # Generate data files in data directory
    create_realistic_csvs(data_dir)
    # Create hierarchy file in outputs directory using data from data directory
    merge_hierarchy(data_dir, output_dir / "hierarchy.csv")
