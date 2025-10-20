from mgrs import *
m = MGRS()
def getMGR():
    lat = float(input("Enter Latitude: "))
    lon = float(input("enter longitude: "))
    mgr = m.toMGRS(lat,lon)
    print(mgr)
def gps():
    mgr = input("Enter MGR: ")
    lat_lon = m.toLatLon(mgr)
    print(f"latitude = {lat_lon[0]}, longitude = {lat_lon[1]}")
print("-"*50)
print("1. GET MGR")
print("2. GET LATITUDE AND LONGITUDE")
print("-"*50)
choice = int(input("enter you choice(option number): "))
if choice == 1:
    getMGR()
elif choice == 2:
    gps()

