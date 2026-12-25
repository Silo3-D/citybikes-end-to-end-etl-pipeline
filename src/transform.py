import pandas as pd


def transform_networks(networks_df):
    df = networks_df.copy()

    df["company"] = df["company"].apply(lambda x: ','.join(x) if isinstance(x, list) else x)
    df["city"] = df["location"].apply(lambda x: x["city"])
    df["country"] = df["location"].apply(lambda x: x["country"])

    df = df.rename(columns={
        "id": "network_id",
        "name": "network_name",
        "company": "company",
    })

    df = df[["network_id", "network_name", "company", "city", "country"]]

    return df

def transform_stations(stations_df):
    df = stations_df.copy()

    df = df.rename(columns={
        "id": "station_id",
        "name": "station_name",
        "latitude": "station_latitude",
        "longitude": "station_longitude",
        "timestamp": "station_timestamp",
        "free_bikes": "free_bikes_available_at_station",
        "empty_slots": "empty_space_in_station"
    })

    df = df[["station_id", "station_name", "station_latitude", "station_longitude", 
             "station_timestamp", "free_bikes_available_at_station", "empty_space_in_station"]]
    return df

def transform_vehicles(vehicles_df):
    df = vehicles_df.copy()

    if df.empty:
        print("No vehicles data available skipping transformation.")
        return df
    

    df["vehicle_kind"] = df["kind"].apply(lambda x: ','.join(x) if isinstance(x, list) else x)

    df = df.rename(columns={
        "id": "vehicle_id",
        "latitude": "vehicle_latitude",
        "longitude": "vehicle_longitude",
        "timestamp": "vehicle_timestamp"
    })

    df = df[["vehicle_id", "vehicle_kind", "vehicle_latitude", "vehicle_longitude", "vehicle_timestamp"]]
    return df

