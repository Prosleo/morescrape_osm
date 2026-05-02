# pip install requests pandas openpyxl

import pandas as pd
import requests


def get_osm_data(bbox):
    """
    get data from OSM uses overpass API.

    Args:
        bbox (dict): A dictionary containing the bounding box coordinates
                     (south, west, north, east).

    Returns:
        list: A list of business data dictionaries, or None if an error occurs.
    """
    south, west, north, east = bbox["south"], bbox["west"], bbox["north"], bbox["east"]
    # Overpass querry to actually find the fucking tings without the fuckin sites
    # Optimized query to prevent 504 Timeouts. Yes fine i used fucking ai to make this whole part im not a neek
    query = f"""
    [out:json][timeout:90];
    (
        nwr["amenity"]({south},{west},{north},{east});
        nwr["shop"]({south},{west},{north},{east});
        );
        out center;
        """

    # Some AI generated code magic here type shi

    overpass_url = "https://overpass-api.de/api/interpreter"

    headers = {
        "User-Agent": "LeadGenScraper/1.0",
        "Content-Type": "application/x-www-form-urlencoded",
    }

    try:
        # Use POST to avoid URL length issues and 406 errors. Thanks for the idea Gemini!
        response = requests.post(overpass_url, data={"data": query}, headers=headers)
        response.raise_for_status()
        data = response.json()
        return data.get("elements", [])
    except Exception as e:
        print(f"Error fetching from Overpass API: {e}")
        return None


def process_data(elements):
    """
    Processes the raw OSM data to extract relevant business information.

    Args:
        elements (list): A list of OSM elements.

    Returns:
        pandas.DataFrame: A DataFrame containing cleaned business data.
    """
    businesses = []
    for elem in elements:
        if "tags" in elem and elem["tags"].get("name"):
            # Fucking filter for buiseness without a website AURA IM MAKING FUCKING LEADDSSSS
            if "website" not in elem["tags"]:
                name = elem["tags"]["name"]
                # Address might be in 'addr:housenumber', 'addr:street', 'addr:postcode'
                address = elem["tags"].get("addr:street", "")
                housenumber = elem["tags"].get("addr:housenumber", "")
                postcode = elem["tags"].get("addr:postcode", "")

                # Combine the fucking adress parts if i can on a big man ting
                full_address = f"{housenumber} {address}".strip()

                category = elem["tags"].get("amenity", elem["tags"].get("shop", ""))

                businesses.append(
                    {
                        "Business Name": name,
                        "Street Address": full_address,
                        "Postcode": postcode,
                        "Category": category,
                    }
                )

    df = pd.DataFrame(businesses)
    # DOUBLE FILTER FOR SPOTS WITHOUT NAMES WHAT THE FLICK WHY DONT THEY GOT NAMES
    df = df[df["Business Name"].notna()]
    return df


def main():
    """
    Main function to orchestrate data extraction and saving to Excel.
    """
    # Bounding Box for the actual scraping area cuz im not tryna scrape the world thats gon be like a Petabyte of data
    bbox = {"south": 51.4583, "west": -0.1818, "north": 51.5208, "east": -0.0953}

    print("Fetching OSM Data...")
    elements = get_osm_data(bbox)

    if elements:
        print("Processing data...")
        df = process_data(elements)

        if not df.empty:
            output_filename = "leads.xlsx"
            try:
                df.to_excel(output_filename, index=False, engine="openpyxl")
                print(f"Data successfully exported to {output_filename}")
            except Exception as e:
                print(f"Error exporting data to Excel: {e}")
        else:
            print("No business data found after processing.")
    else:
        print("Failed to retrieve data from OpenStreetMap.")


if __name__ == "__main__":
    main()
