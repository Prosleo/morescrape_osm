# pip install requests pandas openpyxl

import argparse
import os

import pandas as pd
import requests


def data_osm(bbox):
    """
    get data from OSM uses overpass API.

    needs:
        bbox (dict): contains bounding box coordinates for POI (fortnite reference)
                     (south, west, north, east).

    outputs:
        list: A list of business data.
    """
    south, west, north, east = bbox["south"], bbox["west"], bbox["north"], bbox["east"]
    # Overpass querry to actually find the spots without the sites
    # Optimized query to prevent 504 Timeouts.
    query = f"""
    [out:json][timeout:90];
    (
        nwr["amenity"]({south},{west},{north},{east});
        nwr["shop"]({south},{west},{north},{east});
        );
        out center;
        """

    # Not my code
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


# Not my code


def process_data(elements):
    """
    Processes the OSM data to extract needed business info.

    needs:
        elements (list): OSM elements.

    outputs:
        pandas.DataFrame: DataFrame contains business data.
    """
    businesses = []
    for elem in elements:
        if "tags" in elem and elem["tags"].get("name"):
            # filter for buiseness without a website
            if "website" not in elem["tags"]:
                name = elem["tags"]["name"]
                # Address might be in 'addr:housenumber', 'addr:street', 'addr:postcode'
                address = elem["tags"].get("addr:street", "")
                housenumber = elem["tags"].get("addr:housenumber", "")
                postcode = elem["tags"].get("addr:postcode", "")

                # Combine the adress parts if i can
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
    # DOUBLE FILTER FOR SPOTS WITHOUT NAMES
    df = df[df["Business Name"].notna()]
    return df


def unique_name(base_filename="leads.xlsx"):

    # makes unique filename through appending number cuz i dont want it to overwrite other stuff.

    if not os.path.exists(base_filename):
        return base_filename

    base, ext = os.path.splitext(base_filename)
    counter = 1
    while True:
        new_filename = f"{base}{counter}{ext}"
        if not os.path.exists(new_filename):
            return new_filename
        counter += 1


def main():
    """
    Main function to do data extraction and saving to Excel.
    """

    parser = argparse.ArgumentParser(
        description="Extract local business data from OpenStreetMap."
    )
    parser.add_argument(
        "--south", type=float, help="South coordinate of the bounding box."
    )
    parser.add_argument(
        "--west", type=float, help="West coordinate of the bounding box."
    )
    parser.add_argument(
        "--north", type=float, help="North coordinate of the bounding box."
    )
    parser.add_argument(
        "--east", type=float, help="East coordinate of the bounding box."
    )

    # Parse the arguments FIRST
    args = parser.parse_args()

    # Bounding Box for the actual scraping area cuz im not tryna scrape the world thats gon be like a Petabyte of data
    bbox = {
        "south": args.south if args.south is not None else 51.4583,
        "west": args.west if args.west is not None else -0.1818,
        "north": args.north if args.north is not None else 51.5208,
        "east": args.east if args.east is not None else -0.0953,
    }
    print("Fetching OSM Data...")
    elements = data_osm(bbox)

    if elements:
        print("Processing data...")
        df = process_data(elements)

        if not df.empty:
            output_subdir = "output_data"

            # Checks for subdirectory/makes it
            if not os.path.exists(output_subdir):
                os.makedirs(output_subdir)
                print(f"Created subdirectory: {output_subdir}")

            base_output_path = os.path.join(output_subdir, "leads.xlsx")

            # Can you guess? makes a unique filename when file already there
            output_filename = unique_name(base_output_path)

            try:
                df.to_excel(output_filename, index=False, engine="openpyxl")
                print(f"Data successfully exported to {output_filename}")
            except Exception as e:
                print(f"Error exporting data to Excel: {e}")
        else:
            print("No business data found after processing.")
    else:
        print("Failed to retrieve data from OpenStreetMap.")


def run_complete_scraping(bbox):
    print("Fetching OSM data...")
    elements = data_osm(bbox)

    if elements:
        print("Processing data...")
        df = process_data(elements)

        if not df.empty:
            output_subdir = "output_data"

            if not os.path.exists(output_subdir):
                os.makedirs(output_subdir)
                print(f"Created subdirectory: {output_subdir}")

            base_output_path = os.path.join(output_subdir, "leads.xlsx")
            output_filename = unique_name(base_output_path)

            try:
                df.to_excel(output_filename, index=False, engine="openpyxl")
                print(f"Data saved to {output_filename}")
            except Exception as e:
                print(f"Error saving to Excel: {e}")
        else:
            print("No businesses found.")
    else:
        print("Failed to retrieve data.")


if __name__ == "__main__":
    main()
