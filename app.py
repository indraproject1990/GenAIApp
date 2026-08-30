from flask import Flask, request, jsonify, render_template   
from model import googleai_response
import time

app = Flask(__name__)

@app.route('/', methods=['GET'])
def index():
    return render_template('index.html')

@app.route('/generate', methods=['POST'])
def generate():
    # This is where we'll add our AI logic later
    data = request.get_json()
    system_prompt = "You are a helpful assistant who provides concise and accurate answers"
    user_message = data.get('message')

    if not user_message:
        return jsonify({"error": "No message provided"}), 400

    start_time = time.time()

    try:
        result = googleai_response(system_prompt, user_message)
        result['duration'] = time.time() - start_time
        return jsonify(result)
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True)
