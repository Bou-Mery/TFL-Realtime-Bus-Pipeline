import requests
import json
import time

page = 1
page_size = 100  

while True:
    try:
        url = f"https://api.tfl.gov.uk/StopPoint/Mode/bus?page={page}&pageSize={page_size}"
        response = requests.get(url)
        data = response.json()
        if "$type" in data and "ApiError" in data["$type"]:
            print(f"Erreur API: {data['message']}")
        else:
            print(json.dumps(data))
        
        # Passer à la page suivante
        page += 1
        if len(data.get("stopPoints", [])) < page_size:
            page = 1 
    except Exception as e:
        print(f"Erreur API: {e}")
    
    time.sleep(10)
