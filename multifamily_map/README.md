# Multifamily housing permits per capita by state

A Reddit user [shared this map](https://www.reddit.com/r/dataisbeautiful/comments/zckw2a/oc_building_permits_in_housing_units_per_capita/), which shows blue states grossly underperforming red states in single-family housing permitting:

![Single-family housing permits per capita by state](singlefamily_housing_map.png)

On the theory that maybe blue states are more urban and simply build more multifamily than than single-family housing, I replicated the map for multifamily housing.

As you can see below, a few states (Minnesota, New Jersey) look a little better in the multi-family version; a few others (South Carolina, New Mexico) look a bit worse. But for the most part, the states permitting single-family housing and the states permitting multi-family are the same states.

![Multi-family housing permits per capita by state](multifamily_housing_map.png)

# Replication

To get the input data, run:

```bash
wget https://www.census.gov/construction/bps/xls/stateannual_202299.xls
```

To run the scripts, first install the [`uv` Python package manager](https://docs.astral.sh/uv/).

Thanks to the PEP 723 headers defining dependencies as inline script metadata, you shouldn't need to do any other enviroment setup. Simply run:

```bash
uv run extract_data.py && uv run create_map.py
```

# Data source

The data source is the [U.S. Census Bureau's Building Permits Survey](https://www.census.gov/construction/bps/statemonthlytable.html).
