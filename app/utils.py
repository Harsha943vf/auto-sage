import sqlite3
import os
import requests

def get_gemini_response(prompt):
    api_key = os.getenv("GEMINI_API_KEY")
    api_url = "YOUR_GEMINI_API_ENDPOINT"  # Replace with actual Gemini API endpoint
    headers = {
        "Content-Type": "application/json",
        "x-goog-api-key": api_key  # Adjust based on current Gemini API docs
    }
    data = {
        "contents": [{
            "parts":[{
                "text": prompt
            }]
        }]
    }
    try:
        response = requests.post(api_url, headers=headers, json=data)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        return f"Error: {e}"

def get_vehicle_details(vehicle_name):
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM vehicles WHERE model = ?", (vehicle_name,))
    vehicle = cursor.fetchone()
    conn.close()
    return vehicle

def get_vehicle_image_path(vehicle_name):
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()
    cursor.execute("SELECT image_path FROM vehicles WHERE model = ?", (vehicle_name,))
    image_path = cursor.fetchone()
    conn.close()
    if image_path:
        return image_path[0]
    else:
        return None