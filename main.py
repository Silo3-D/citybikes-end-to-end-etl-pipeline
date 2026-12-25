from dotenv import load_dotenv

from src.extract import extract_networks, extract_stations, extract_vehicles
from src.load import load_to_db
from src.transform import transform_networks, transform_stations, transform_vehicles

load_dotenv()

def run_pipeline():

    print("Starting Extraction")
    networks_df = extract_networks()
    stations_df = extract_stations()
    vehicles_df = extract_vehicles()

    print("Starting Transformation")
    networks_df = transform_networks(networks_df)
    stations_df = transform_stations(stations_df)
    vehicles_df = transform_vehicles(vehicles_df)

    print("Loading To DB")
    load_to_db(networks_df, "networks")
    load_to_db(stations_df, "stations")
    load_to_db(vehicles_df, "vehicles")

    print("Loaded To DB Successfully!")

if __name__ == "__main__":
    run_pipeline()
