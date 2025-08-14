Urban indicators: Districts in Oslo
- All the urban analyses carried out use data from Oslo

The analysis will include answers to:

- What has the population growth been in each district during a 5 year period?

- How easy is it to walk to restaurants with vegan dietary requirements from Oslo Centralstation? 

- Is there a correlation between education level, income and housing prices in the districts of Oslo?

- How much of Oslo is green spaces? 

Method:

analysis_1_population_growth.ipynb
This tool involves analyzing population growth during a 5 year period in the districts of Oslo. This is done by joining datasets that contain grid population information and district polygons. The aim is to see what grid cells intersect the district polygons, and calculate the total population in each district for both years. The result is visualizations showing how much the population has grown in each district. 

analysis_2_network.ipynb
This tool calculates the shortest path between an origin point, Oslo Centralstation, and many destination points. These destination points are restaurants that cater to vegan dietary requirements according to Open Street Map. The results of this analysis was visualizations that show these shortest paths with their distance in meters and time.  

analysis_3_wealth_correlations.ipynb
This analysis involves looking at different factors in each district and seeing if they correlate. These factors involve education level, housing prices and income. These datasets are joined with geograpical data containing district polygons and creating classes from the data. These classes are then visualized and compared to see if the same areas have the highest income, education level and housing prices. 

analysis_4_greenarea.ipynb
This analysis calculates the area of green spaces in each district to see how green Oslo is. For the analysis, data of parks and landuse areas as grass are used. The geometries of these areas are joined with the districts to find what areas are located in which district. Then the amount of green area for each district are calculated and visualized. 

main.py
Functions made to use in the analyses.

Data:

Befolkning_0301_Oslo_25833_BefolkningsstatistikkRutenett250m2018_GML.gml
- Statistisk Sentralbyrå

Befolkning_0301_Oslo_25833_BefolkningsstatistikkRutenett250m2023_GML.gml
- Statistisk Sentralbyrå

husholdningsinntekt-ette.csv
- Oslo kommune

Median totalpris_for_boliger_i_Oslo_2023.csv
- Oslo kommune

Utdanning_i_Oslo_2023.csv
- Oslo kommune

oslo_bydeler_befolkning_2024.geojson
- Lecture

network of streets in Oslo and restaurants
- Open Street Map 

parks and green spaces in Oslo
- Open Street Map
