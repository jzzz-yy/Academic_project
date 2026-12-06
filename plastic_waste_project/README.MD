# Global Plastic Waste Analysis (2023)

A data mining and exploratory data analysis (EDA) project examining country-wise global plastic waste generation, recycling rates, coastal waste risk, and primary pollution sources across 165 countries.

## Overview
- **Dataset:** [Global Plastic Waste 2023: A Country-Wise Analysis](https://www.kaggle.com/datasets/prajwaldongre/global-plastic-waste-2023-a-country-wise-analysis/code) (`Plastic Waste Around the World.csv` — 165 rows, 6 columns, no missing or duplicate values).
- **Features Analyzed:**
  - `Country`
  - `Total_Plastic_Waste_MT` (Metric Tons)
  - `Main_Sources`
  - `Recycling_Rate`
  - `Per_Capita_Waste_KG`
  - `Coastal_Waste_Risk`
- **Key Insights:**
  - **Top Waste Producers:** China (59.08 MT), United States (42.02 MT), and India (26.33 MT).
  - **Primary Source:** `Consumer_Packaging` is the dominant source of plastic waste globally (131 out of 165 countries).
- **Visualizations:**
  - Bar chart of the overall distribution of main plastic waste sources.
  - World choropleth map plotting the global distribution of plastic pollution sources using GeoPandas and Natural Earth shapefiles.

## Built With
- Python 3
- Pandas & NumPy
- Matplotlib & Seaborn
- GeoPandas
- Google Colab / Jupyter Notebook

## How to Run
1. Download the dataset (`Plastic Waste Around the World.csv`) from Kaggle and upload it to your working directory (or `/content/` in Google Colab).
2. Download and unzip the Natural Earth countries shapefile (`ne_10m_admin_0_countries.shp`) by uncommenting the `!wget` and `!unzip` lines in the notebook.
3. Install dependencies if running locally:
   ```bash
   pip install pandas numpy matplotlib seaborn geopandas
