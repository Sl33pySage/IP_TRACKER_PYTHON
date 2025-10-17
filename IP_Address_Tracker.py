import requests



try:
    ip_address = input("Enter IP Address to locate:")
    res = requests.get(f"http://ip-api.com/json/{ip_address}")
    res = res.json()
    print("IP Address:", res["query"])
    print("Country:", res["country"])
    print("Region:", res["regionName"])
    print("City:", res["city"])
    print("Zip:", res["zip"])
    print("Latitude:", res["lat"])
    print("Longitude:", res["lon"])
    print("ISP:", res["isp"])

except:
    res.status_code(400)
