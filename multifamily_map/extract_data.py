# /// script
# requires-python = ">=3.13"
# dependencies = [
#     "pandas",
# ]
# ///
import pandas as pd

def extract_building_permits():
    """Extract multifamily housing permits data from Census file"""
    # Read the Excel file without headers
    df_raw = pd.read_excel('stateannual_202299.xls', sheet_name=0, header=None)
    
    # Extract relevant data - states have indentation (spaces) in column 0
    # Column 5 contains "5 Units or More" data
    permits_data = []
    
    for i, row in df_raw.iterrows():
        if pd.notna(row.iloc[0]) and isinstance(row.iloc[0], str):
            state_name = row.iloc[0].strip()
            
            # Check if this looks like a state (has some indentation but not too much, and is a reasonable length)
            if (len(state_name) > 3 and len(state_name) < 20 and 
                not any(word in state_name.lower() for word in ['region', 'division', 'united states']) and
                pd.notna(row.iloc[5]) and isinstance(row.iloc[5], (int, float))):
                
                permits_data.append({
                    'state': state_name,
                    'multifamily_units': row.iloc[5]
                })
    
    df_permits = pd.DataFrame(permits_data)
    
    # Filter to actual US states
    us_states = [
        'Alabama', 'Alaska', 'Arizona', 'Arkansas', 'California', 'Colorado', 'Connecticut',
        'Delaware', 'Florida', 'Georgia', 'Hawaii', 'Idaho', 'Illinois', 'Indiana', 'Iowa',
        'Kansas', 'Kentucky', 'Louisiana', 'Maine', 'Maryland', 'Massachusetts', 'Michigan',
        'Minnesota', 'Mississippi', 'Missouri', 'Montana', 'Nebraska', 'Nevada', 'New Hampshire',
        'New Jersey', 'New Mexico', 'New York', 'North Carolina', 'North Dakota', 'Ohio',
        'Oklahoma', 'Oregon', 'Pennsylvania', 'Rhode Island', 'South Carolina', 'South Dakota',
        'Tennessee', 'Texas', 'Utah', 'Vermont', 'Virginia', 'Washington', 'West Virginia',
        'Wisconsin', 'Wyoming'
    ]
    
    df_permits = df_permits[df_permits['state'].isin(us_states)].copy()
    
    print(f"Extracted building permits data for {len(df_permits)} states:")
    print(df_permits.head(10))
    
    return df_permits

def extract_population():
    """Extract population data from Wikipedia"""
    url = "https://en.wikipedia.org/wiki/List_of_U.S._states_and_territories_by_population"
    
    # Read the main table
    tables = pd.read_html(url)
    df = tables[0]  # First table has the state population data
    
    # Flatten multi-level columns
    df.columns = [col[0] if col[1] == col[0] else f"{col[0]}_{col[1]}" for col in df.columns]
    
    # Extract state and 2020 population (closest to 2022)
    state_col = 'State or territory'
    pop_col = 'Census population[8][9][a]_April 1, 2020'
    
    pop_data = df[[state_col, pop_col]].copy()
    pop_data.columns = ['state', 'population']
    
    # Clean population data
    pop_data['population'] = pd.to_numeric(pop_data['population'], errors='coerce')
    
    # Remove non-state rows
    pop_data = pop_data.dropna()
    pop_data = pop_data[pop_data['population'] > 100000]  # Filter out small territories
    
    print(f"\nExtracted population data for {len(pop_data)} states:")
    print(pop_data.head(10))
    
    return pop_data

if __name__ == "__main__":
    print("=== EXTRACTING BUILDING PERMITS DATA ===")
    permits = extract_building_permits()
    
    print("\n=== EXTRACTING POPULATION DATA ===")
    population = extract_population()
    
    print("\n=== MERGING DATA ===")
    merged = pd.merge(permits, population, on='state', how='inner')
    merged['per_capita_units'] = merged['multifamily_units'] / merged['population']
    
    print(f"Successfully merged data for {len(merged)} states:")
    print(merged[['state', 'multifamily_units', 'population', 'per_capita_units']].sort_values('per_capita_units', ascending=False))
    
    # Save the data
    merged.to_csv('multifamily_housing_data.csv', index=False)
    print("\nData saved to multifamily_housing_data.csv")