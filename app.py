from flask import Flask, request, jsonify, render_template, send_file,send_from_directory
from Ai_Model import SARIMAXmodel
import os
import numpy as np
import math

app = Flask(__name__)

@app.route('/templates/index.html', methods=['GET'])
def render():
    return render_template('index.html')

@app.route('/data/Data.csv', methods=['GET'])
def get_csv():
    # Replace 'path/to/your/csv/file.csv' with the actual path to your CSV file
    csv_path = 'data/Data.csv'
    

    # Send the CSV file to the client
    return send_file(csv_path, as_attachment=True)

@app.route('/templates/index.html', methods=['POST'])
def predict():
    data = request.json  # Assuming input is sent as JSON
    user_input = data['input']  # Assuming input is in a field called 'input'
    print(user_input)
    # user_input = np.array(user_input).astype(date())
    # user_input = np.reshape(user_input, (-1, 22))
    # Call your model function to process the input
    result = SARIMAXmodel.predict(user_input)
    result = math.ceil(result)
    # result = result.tolist()
    
    # result_prob = result_array.tolist()
    # Return the result as JSON
    return jsonify({'result': result})


if __name__ == '__main__':
    app.run(debug=False, port=5500)  # Run the Flask app