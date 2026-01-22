from dotenv import load_dotenv
load_dotenv()
from flask import Flask, request, jsonify
import uuid, json
from datetime import datetime

# Paste minimal pieces from notebook into this script
LEVELS = ['HighSchool', 'Diploma', 'Undergraduate', 'Masters', 'PhD']

USERS = {}
APPLICATIONS = {}

def eligibility_check(user_profile, scholarship):
    # This function should match the notebook's eligibility function
    # For brevity, a simplified version is used here
    if scholarship.get('eligible_countries') and user_profile.get('country') not in scholarship.get('eligible_countries'):
        return {'qualified': False, 'score': 0.0, 'reasons': ['Country not eligible']}
    return {'qualified': True, 'score': 0.8, 'reasons': ['Quick check passed']}

app = Flask(__name__)

@app.route('/register_user', methods=['POST'])
def register_user():
    payload = request.json
    user_id = str(uuid.uuid4())
    payload['user_id'] = user_id
    USERS[user_id] = payload
    return jsonify({'user_id': user_id})

@app.route('/check_eligibility', methods=['POST'])
def check_eligibility_route():
    payload = request.json
    user_id = payload.get('user_id')
    scholarship = payload.get('scholarship')
    user_profile = USERS.get(user_id)
    if not user_profile:
        return jsonify({'error': 'user not found'}), 404
    res = eligibility_check(user_profile, scholarship)
    return jsonify(res)

@app.route('/start_application', methods=['POST'])
def start_application():
    payload = request.json
    user_id = payload.get('user_id')
    scholarship = payload.get('scholarship')
    app_id = str(uuid.uuid4())
    APPLICATIONS[app_id] = {
        'app_id': app_id,
        'user_id': user_id,
        'scholarship': scholarship,
        'status': 'Drafted',
        'created_at': datetime.utcnow().isoformat()
    }
    return jsonify({'application_id': app_id})

@app.route('/application_status/<app_id>')
def application_status(app_id):
    app_obj = APPLICATIONS.get(app_id)
    if not app_obj:
        return jsonify({'error': 'not found'}), 404
    return jsonify(app_obj)

if __name__ == '__main__':
    print('Run this file with: python scholarship_agent_model.py')
    app.run(debug=True)
