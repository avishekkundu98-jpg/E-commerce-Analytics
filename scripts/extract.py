import os
import json
from datetime import datetime
import requests

api_url = "https://dummyjson.com/products?limit=0"

output_dir= os.path.dirname(os.path.dirname(__file__))
output_file= "products_raw.json"


os.makedirs(os.path.join(output_dir,"data/raw"),exist_ok=True)

output_dir=os.path.join(output_dir,"data/raw")

try:

    response= requests.get(api_url,timeout=30)

    # if API returns any error raise exception

    response.raise_for_status()

    # converting raw response to dictionary

    data=response.json()

    products_raw= os.path.join(output_dir,output_file)

    # saving raw response

    with open(products_raw,'w') as file:

        json.dump(data,file)

    print("Extraction successfull")


except requests.exceptions.RequestException as Error:

    print(f" API failed to respond {Error}")

except requests.exceptions.HTTPError as Error:

    print(f"HTTP error occured {Error}")






