from skyfield.api import Topos, load
import time

def track_iss():
    # Load timescale and satellite data
    ts = load.timescale()
    satellites = load.tle_file('http://celestrak.com/NORAD/elements/stations.txt')
    
    # Find ISS in the list
    iss = None
    for sat in satellites:
        if 'ISS' in sat.name:
            iss = sat
            break

    if not iss:
        print("ISS not found in TLE data.")
        return

    print("Tracking ISS position. Press Ctrl+C to stop.")

    try:
        while True:
            t = ts.now()
            geocentric = iss.at(t)
            subpoint = geocentric.subpoint()

            print(f"Time: {t.utc_strftime('%Y-%m-%d %H:%M:%S UTC')}")
            print(f"Latitude: {subpoint.latitude.degrees:.2f}°")
            print(f"Longitude: {subpoint.longitude.degrees:.2f}°")
            print(f"Altitude: {subpoint.elevation.km:.2f} km")
            print("-" * 30)
            
            time.sleep(5)  # Update every 5 seconds
    except KeyboardInterrupt:
        print("Tracking stopped.")

if __name__ == "__main__":
    track_iss()

