import pandas as pd
import plotly.express as px
from pathlib import Path
from typing import Union

def build_icicle(data_path: Union[Path, str], output_html: Union[Path, str]):
    data_path = Path(data_path)
    output_html = Path(output_html)

    df = pd.read_csv(data_path)
    import plotly.graph_objects as go

    fig1 = px.scatter(
        df,
        x='gdp',
        y='life_exp',
        size='population',
        color='continent',
        hover_name='country',
        title='GDP vs Life Expectancy by Country',
        labels={
            'gdp': 'GDP per capita (USD)',
            'life_exp': 'Life Expectancy (years)',
            'population': 'Population (millions)'
        },
        height=600
    )

    fig2 = px.scatter(
        df,
        x='urban_pct',
        y='population_density',
        size='population',
        color='gdp',
        hover_name='country',
        title='Population Density vs Urbanization',
        labels={
            'urban_pct': 'Urban Population (%)',
            'population_density': 'Population Density',
            'gdp': 'GDP per capita (USD)'
        },
        height=600
    )

    fig3 = px.box(
        df,
        x='continent',
        y='development_index',
        title='Development Index Distribution by Continent',
        points='all',
        hover_name='country',
        height=600
    )

    fig4 = px.treemap(
        df,
        path=[px.Constant('World'), 'continent', 'country'],
        values='population',
        title='Population Distribution by Continent and Country',
        height=700
    )

    output_html.parent.mkdir(parents=True, exist_ok=True)
    
    combined_fig = go.Figure()
    for trace in fig1.data:
        combined_fig.add_trace(trace)
    
    for trace in fig2.data:
        combined_fig.add_trace(trace)
        
    for trace in fig3.data:
        combined_fig.add_trace(trace)
        
    for trace in fig4.data:
        combined_fig.add_trace(trace)
    
    combined_fig.update_layout(
        title="World Demographics Dashboard",
        height=2500,
        showlegend=True,
        grid={'rows': 4, 'columns': 1, 'pattern': 'independent'},
        template='plotly_white'
    )
    
    combined_fig.write_html(str(output_html))
    print(f"✅ Dashboard saved to {output_html}")


if __name__ == "__main__":
    script_dir = Path(__file__).parent
    data_dir = script_dir.parent / 'data'
    output_dir = script_dir.parent / 'outputs'
    
    # Ensure output directory exists
    output_dir.mkdir(parents=True, exist_ok=True)
    
    build_icicle(
        data_path=output_dir / "hierarchy.csv",
        output_html=output_dir / "dashboard.html"
    )
