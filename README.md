# World Demographics Dashboard

An interactive data visualization project that displays global demographic data through multiple interactive plots using Python, Pandas, and Plotly.

## Project Structure

```
PL-data-analytics/
├── data/                  # Data directory for CSV files
│   ├── continents.csv    # Continent-level data
│   ├── countries.csv     # Country information
│   └── country_stats.csv # Detailed country statistics
├── outputs/              # Generated visualization files
│   ├── hierarchy.csv    # Processed data for visualization
│   └── dashboard.html   # Interactive dashboard
└── scripts/             # Python source code
    ├── data_gen.py     # Data generation script
    └── viz.py          # Visualization generation script
```

## Features

The dashboard includes four interactive visualizations:

1. **GDP vs Life Expectancy Scatter Plot**
   - Size of bubbles represents population
   - Color-coded by continent
   - Interactive hover information

2. **Population Density vs Urbanization Scatter Plot**
   - Size of bubbles represents population
   - Color gradient based on GDP
   - Interactive tooltips

3. **Development Index Distribution**
   - Box plots showing distribution by continent
   - Individual country points displayed
   - Development index combines GDP, life expectancy, and urbanization

4. **Population Distribution Treemap**
   - Hierarchical view of population distribution
   - World → Continent → Country hierarchy
   - Interactive zooming and navigation

## Dataset

The project uses a rich dataset containing information about 30 countries across all continents, including:

- Population (millions)
- GDP per capita (USD)
- Life expectancy (years)
- Urban population percentage
- Derived metrics (population density, development index)

## Setup and Usage

1. Clone the repository:
   ```bash
   git clone https://github.com/iarakaz/icicle-plot.git
   cd icicle-plot
   ```

2. Create and activate a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. Install dependencies:
   ```bash
   pip install pandas plotly pathlib typing
   ```

4. Generate the data and create visualizations:
   ```bash
   python scripts/data_gen.py
   python scripts/viz.py
   ```

5. Open `outputs/dashboard.html` in a web browser to view the interactive dashboard.

## Dependencies

- Python 3.6+
- pandas
- plotly
- pathlib
- typing

## Implementation Details

### Data Generation (`data_gen.py`)
- Creates realistic demographic data for 30 countries
- Generates continent-level information
- Calculates derived metrics like population density and development index
- Uses pathlib for robust path handling

### Visualization (`viz.py`)
- Creates multiple interactive plots using Plotly
- Combines visualizations into a single dashboard
- Implements responsive design with proper sizing and layout
- Uses modern Python path handling with pathlib

## License

MIT License

## Author

[iarakaz](https://github.com/iarakaz)

## Contributing

Contributions, issues, and feature requests are welcome! Feel free to check the [issues page](https://github.com/iarakaz/icicle-plot/issues).
