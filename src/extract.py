import pandas as pd
import requests

BASE_URL = "https://api.citybik.es/v2"

def extract_networks():
    url = f"{BASE_URL}/networks"
    response = requests.get(url, timeout=30)
    response.raise_for_status()

    data = response.json()["networks"]
    networks_df = pd.DataFrame(data)

    return networks_df


def extract_stations(network_id="divvy"):
    url = f"{BASE_URL}/networks/{network_id}"
    response = requests.get(url, timeout=30)
    response.raise_for_status()

    data = response.json()["network"].get("stations", [])
    stations_df = pd.DataFrame(data)

    return stations_df
    
def extract_vehicles(network_id="divvy"):
    url = f"{BASE_URL}/networks/{network_id}"
    response = requests.get(url, timeout=30)
    response.raise_for_status()

    data = response.json()["network"].get("vehicles", [])
    vehicles_df = pd.DataFrame(data)

    return vehicles_df

if __name__ == "__main__":
    print(extract_networks())
    print(extract_stations())
    print(extract_vehicles())

    vehicles_df = extract_vehicles()
    if vehicles_df is None or vehicles_df.empty:
        print("No vehicles data available for the specified network.")
    else:
        print(vehicles_df)