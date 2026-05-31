#!/usr/bin/env python3
"""
Weather CLI using wttr.in JSON (no API key).
Usage: python weather_cli.py [city]
"""

import sys
import urllib.request
import urllib.parse
import json


def fetch(city):
    url = f'https://wttr.in/{urllib.parse.quote(city)}?format=j1'
    req = urllib.request.Request(url, headers={'User-Agent': 'curl/7.68.0'})
    with urllib.request.urlopen(req, timeout=10) as resp:
        return json.load(resp)


def format_current(data):
    cc = data.get('current_condition', [{}])[0]
    temp = cc.get('temp_C', '?')
    desc = cc.get('weatherDesc', [{}])[0].get('value', '?')
    humidity = cc.get('humidity', '?')
    wind = cc.get('windspeedKmph', '?')
    feels = cc.get('FeelsLikeC', '?')
    return f"Now: {temp}°C, {desc} (feels like {feels}°C)\nHumidity: {humidity}%  Wind: {wind} km/h"


def format_forecast(data, days=3):
    out = []
    weather = data.get('weather', [])[:days]
    for day in weather:
        date = day.get('date')
        maxt = day.get('maxtempC', '?')
        mint = day.get('mintempC', '?')
        avg = day.get('avgtempC', '?')
        desc = day.get('hourly', [{}])[0].get('weatherDesc', [{}])[0].get('value', '?')
        out.append(f"{date}: {avg}°C (min {mint}°C / max {maxt}°C) - {desc}")
    return "\n".join(out)


def main():
    if len(sys.argv) > 1:
        city = " ".join(sys.argv[1:])
    else:
        city = input("Enter city (e.g., London or Delhi): ").strip()
        if not city:
            print("No city entered, exiting.")
            return
    try:
        data = fetch(city)
    except Exception as e:
        print("Error fetching weather:", e)
        return
    print(f"Weather for {city}\n" + "-" * (8 + len(city)))
    print(format_current(data))
    print("\n3-day forecast:")
    print(format_forecast(data, 3))


if __name__ == '__main__':
    main()
