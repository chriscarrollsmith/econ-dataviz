# /// script
# requires-python = ">=3.13"
# dependencies = [
#     "pandas",
#     "plotly",
# ]
# ///
import pandas as pd
import plotly.express as px

def create_choropleth_map():
    """Create choropleth map of multifamily housing per capita"""
    
    # Load the processed data
    df = pd.read_csv('multifamily_housing_data.csv')
    
    print(f"Loaded data for {len(df)} states")
    print("Data range:")
    print(f"Min per capita: {df['per_capita_units'].min():.6f}")
    print(f"Max per capita: {df['per_capita_units'].max():.6f}")
    print(f"Mean per capita: {df['per_capita_units'].mean():.6f}")
    
    # Map state names to abbreviations for USA-states locationmode
    state_abbrev_map = {
        'Alabama': 'AL', 'Alaska': 'AK', 'Arizona': 'AZ', 'Arkansas': 'AR', 'California': 'CA',
        'Colorado': 'CO', 'Connecticut': 'CT', 'Delaware': 'DE', 'Florida': 'FL', 'Georgia': 'GA',
        'Hawaii': 'HI', 'Idaho': 'ID', 'Illinois': 'IL', 'Indiana': 'IN', 'Iowa': 'IA',
        'Kansas': 'KS', 'Kentucky': 'KY', 'Louisiana': 'LA', 'Maine': 'ME', 'Maryland': 'MD',
        'Massachusetts': 'MA', 'Michigan': 'MI', 'Minnesota': 'MN', 'Mississippi': 'MS', 'Missouri': 'MO',
        'Montana': 'MT', 'Nebraska': 'NE', 'Nevada': 'NV', 'New Hampshire': 'NH', 'New Jersey': 'NJ',
        'New Mexico': 'NM', 'New York': 'NY', 'North Carolina': 'NC', 'North Dakota': 'ND', 'Ohio': 'OH',
        'Oklahoma': 'OK', 'Oregon': 'OR', 'Pennsylvania': 'PA', 'Rhode Island': 'RI', 'South Carolina': 'SC',
        'South Dakota': 'SD', 'Tennessee': 'TN', 'Texas': 'TX', 'Utah': 'UT', 'Vermont': 'VT',
        'Virginia': 'VA', 'Washington': 'WA', 'West Virginia': 'WV', 'Wisconsin': 'WI', 'Wyoming': 'WY'
    }
    
    # Add state abbreviations
    df['state_abbrev'] = df['state'].map(state_abbrev_map)
    
    print(f"Successfully mapped {df['state_abbrev'].notna().sum()} out of {len(df)} states to abbreviations")
    
    # Create color scale breaks using quartiles
    quartiles = df['per_capita_units'].quantile([0, 0.25, 0.5, 0.75, 1.0])
    print("\nQuartile breaks:")
    for i, q in enumerate(quartiles):
        print(f"Q{i}: {q:.6f}")
    
    # Create the choropleth map using built-in USA boundaries
    fig = px.choropleth(
        df,
        locations='state_abbrev',
        color='per_capita_units',
        locationmode="USA-states",
        scope="usa",
        color_continuous_scale=['#8B4513', '#CD853F', '#20B2AA', '#008B8B'],
        title='New multifamily housing units authorized in 2022, per capita',
        hover_name='state',
        labels={'per_capita_units': 'Units per capita'}
    )
    
    # Update the map to use Albers USA projection
    fig.update_geos(
        projection_type="albers usa",
        showlakes=True,
        lakecolor='LightBlue',
        showsubunits=True,
        subunitcolor="White"
    )
    
    # Update layout with specifications
    fig.update_layout(
        title={
            'text': 'New multifamily housing units authorized in 2022, per capita',
            'x': 0.5,
            'xanchor': 'center',
            'font': {'size': 18}
        },
        coloraxis_colorbar=dict(
            title="Units per capita",
            tickmode="linear",
            tick0=0,
            dtick=0.001,
            thickness=15,
            len=0.7
        ),
        annotations=[
            dict(
                text="Main data source: https://www.census.gov/construction/bps/statemonthlytable.html<br>" +
                     "Population data: U.S. Census Bureau 2020 estimates",
                showarrow=False,
                xref="paper", yref="paper",
                x=0.5, y=-0.05, xanchor='center', yanchor='top',
                font=dict(size=10)
            )
        ],
        width=1200,
        height=800
    )
    
    # Add improved hover template
    fig.update_traces(
        hovertemplate="<b>%{hovertext}</b><br>" +
                      "Multifamily units: %{customdata[0]:,}<br>" +
                      "Population: %{customdata[1]:,}<br>" +
                      "Per capita: %{z:.6f}<br>" +
                      "<extra></extra>",
        customdata=df[['multifamily_units', 'population']].values
    )
    
    return fig

def main():
    """Main function to create and save the map"""
    
    print("Creating choropleth map...")
    fig = create_choropleth_map()
    
    # Save as HTML (interactive)
    fig.write_html("multifamily_housing_map.html")
    print("Interactive map saved as: multifamily_housing_map.html")
    
    # Save as SVG (vector)
    try:
        fig.write_image("multifamily_housing_map.svg", width=1200, height=800)
        print("Vector map saved as: multifamily_housing_map.svg")
    except Exception as e:
        print(f"Could not save SVG: {e}")
    
    print("\nMap should now show colors properly!")

if __name__ == "__main__":
    main()
