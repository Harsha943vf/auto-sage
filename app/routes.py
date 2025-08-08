from app import app
from flask import jsonify, request, render_template, url_for
from app.utils import get_gemini_response, get_vehicle_details, get_vehicle_image_path

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/compare')
def compare_page():
    return render_template('compare.html')

@app.route('/api/compare', methods=['POST'])
def compare_vehicles():
    data = request.get_json()
    vehicle1 = data.get('vehicle1')
    vehicle2 = data.get('vehicle2')
    if not vehicle1 or not vehicle2:
        return jsonify({"error": "vehicle1 and vehicle2 are required"}), 400

    veh1_details = get_vehicle_details(vehicle1)
    veh2_details = get_vehicle_details(vehicle2)

    if veh1_details and veh2_details:
        prompt = f"Compare {veh1_details[1]} and {veh2_details[1]} specifications and reviews."
        response = get_gemini_response(prompt)
        veh1_image = get_vehicle_image_path(vehicle1)
        veh2_image = get_vehicle_image_path(vehicle2)

        return jsonify({
            "comparison": response,
            "vehicle1_image": veh1_image,
            "vehicle2_image": veh2_image
        })
    else:
        return jsonify({"error": "One or both vehicles not found in database."}), 404