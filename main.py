import geopandas as gpd
import osmnx
from shapely.geometry import LineString


def joining_datasets(dataset1, dataset2, how="inner", predicate="intersects", name1="dataset1", name2="dataset2"):
    """
    The function first checks if the two datasets have the same crs, and if they
    dont it raises an AssertionError with a message. It then uses the geopandas 
    library to combine the two datasets based on their spatial relationship.

    Parameters:
    ----------
    dataset1 - first geodataframe 
    dataset2 - second geodataframe 

    how - type of join, default = inner
    predicate - spatial relationship used for join, default = intersects 

    name1 = label for the first dataset
    name2 = label for the second dataset
    
    Returns:
    --------
    joined_DataFrames - GeoDataFrame resulting from the spatial join
    """
    assert dataset1.crs == dataset2.crs, (
        f"CRS does not match: {name1} has {dataset1.crs}, {name2} has {dataset2.crs}"
    )

    joined_DataFrames = gpd.sjoin(dataset1, dataset2, how=how, predicate=predicate)

    return joined_DataFrames


def group_and_sum(dataset, group_by_column, sum_by_column):
    """
    This function performs a grouping and aggregation on a given dataset. It 
    groups data by a specified column, and then calculates the sum of another
    column in each group. Then it converts the results (Series) into a dataframe.

    Parameters:
    ----------
    dataset - dataframe or geodataframe containing the data to be grouped and
              summed  

    group_by_column - name of the column to group by

    sum_by_column - name of the column to sum within each group
              
    Returns:
    --------
    pop_per_district - DataFrame 
    """
    grouped_districts_pop = dataset.groupby(group_by_column)

    pop_per_district = grouped_districts_pop[sum_by_column].sum()

    pop_per_district = pop_per_district.to_frame()
    pop_per_district = pop_per_district.reset_index()
    
    return pop_per_district



def percentage_change(pop_new, pop_old, column_name_old, column_name_new):
    """
    The function calculates the percentage change in population between 
    two datasets. Then it converts the initial pandas Series to a dataframe 
    and the new column is renamed to provide context. 

    Parameters:
    ----------
    pop_new - population data for the more recent year
    pop_old - population data for the earlier year
    column_name_old - old column name as a string
    column_name_new - new column name as a string 

    Returns:
    --------
    pop_per_district - a dataframe with one column containing the percentage change
    """

    assert (pop_old[column_name_old] > 0).all(), f"All values inn pop_old must be greater than 0, cant divide by zero"

    percentage_change = ((pop_new[column_name_old] - pop_old[column_name_old]) / (pop_old[column_name_old])) *100

    colum_name_old = percentage_change.name

    percentage_change = percentage_change.to_frame()

    percentage_change = percentage_change.rename(columns={colum_name_old: column_name_new})

    return percentage_change


def shortest_path_analysis(graph, origin_id, destination_id, weight="length"):
    """
    This function performs a shortest path calculation between origins and 
    destinations. It iterates through a list of origin and destination nodes,
    computes the shortest path for each origin and destination pair and collects 
    the results in lists. 

    Parameters:
    ----------   
    graph - graph representation of network
    origin_id - list of node IDs representing the starting points
    destination_id - list of node IDs representing the end points 
    
    Returns:
    --------
    path_list - list of shortest paths
    origin_list - list of origin nodes that match the order of the path list 
    destination_list - list of destination nodes that match the order of the 
                        path list 
    """
    path_list = []
    origin_list = []
    destination_list = []

    for origin in origin_id:

        for destination in destination_id:

            route = osmnx.shortest_path(graph, origin, destination, weight)

            path_list.append(route)
            origin_list.append(origin)
            destination_list.append(destination)

    return path_list, origin_list, destination_list


def linestring_from_route(nodeID_list, nodes_from_graph):
    """
    This function takes a list of node IDs and creates a LineString from the
    geometries of those nodes. These LineStrings represents the paths of routes.

    Parameters:
    ----------
    nodeID_list - list of lists 
    nodes_from_graph - geodataframe containing nodes from graph 

    Returns:
    --------
    linestring_list - list of LineString objects 
    """
    linestring_list = []

    for list in nodeID_list:

        route_nodes = nodes_from_graph.loc[list]

        route_line = LineString(route_nodes.geometry.values)

        linestring_list.append(route_line)    

    return linestring_list