import json
import urllib.request
from datetime import datetime, timezone, timedelta

STATE_FILE = "count_state.json"

# พิกัด (ตัวอย่าง: เชียงใหม่) - หากต้องการเปลี่ยนเป็นจังหวัดอื่นแก้เลขตรงนี้ได้
#LAT = 18.7883
#LON = 98.9853
# พิกัด (ตัวอย่าง: แพร่) - หากต้องการเปลี่ยนเป็นจังหวัดอื่นแก้เลขตรงนี้ได้
LAT = 18.1446
LON = 100.1403
def fetch_json(url):
    req = urllib.request.Request(url, headers={"User-Agent": "ESP32-GitHub-Weather/1.0"})
    with urllib.request.urlopen(req, timeout=15) as resp:
        return json.loads(resp.read().decode("utf-8"))

def main():
    # 1. ดึงอุณหภูมิ (°C)
    weather_url = (
        f"https://api.open-meteo.com/v1/forecast"
        f"?latitude={LAT}&longitude={LON}&current=temperature_2m&timezone=Asia%2FBangkok"
    )
    weather = fetch_json(weather_url)
    temp = float(weather["current"]["temperature_2m"])

    # 2. ดึงค่า PM2.5 (µg/m³)
    air_url = (
        f"https://air-quality-api.open-meteo.com/v1/air-quality"
        f"?latitude={LAT}&longitude={LON}&current=pm2_5&timezone=Asia%2FBangkok"
    )
    air = fetch_json(air_url)
    pm25 = float(air["current"]["pm2_5"])

    tz_th = timezone(timedelta(hours=7))
    now_str = datetime.now(tz_th).strftime("%Y-%m-%d %H:%M")

    data = {
        "temp": round(temp, 1),
        "pm25": round(pm25, 1),
        "updated_at": now_str
    }

    with open(STATE_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)

    print(f"Updated -> Temp: {data['temp']} C | PM2.5: {data['pm25']} | At: {now_str}")

if __name__ == "__main__":
    main()
