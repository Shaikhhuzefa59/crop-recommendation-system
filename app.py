from flask import Flask, render_template, request
from flask import send_file
import pandas as pd
import numpy as np
import pickle
import os, sys

app = Flask(__name__)

model = pickle.load(open(r'C:\Users\Admin\Desktop\New folder\crop-recommendation-system\model\rfe_model.pkl','rb'))
encoder = pickle.load(open(r'C:\Users\Admin\Desktop\New folder\crop-recommendation-system\model\label_encoder.pkl','rb'))


@app.route('/')
def index():
    return render_template('index.html')
@app.route('/about')
def about():
    return render_template('about.html')

@app.route('/predict', methods=['POST'])
def predict():
    try:
        n = float(request.form['N'])
        p = float(request.form['P'])
        k = request.form['K']
        temperature = float(request.form['temperature'])
        humidity = float(request.form['humidity'])
        ph = float(request.form['ph'])
        rainfall = float(request.form['rainfall'])

        #convert data into array
        features = pd.DataFrame([[n,p,k,temperature,humidity,ph, rainfall]],
         columns=['N', 'P', 'K', 'temperature', 'humidity', 'ph', 'rainfall'])

        prediction = model.predict(features)
        output = encoder.inverse_transform(prediction)

        return render_template('index.html', prediction_text=f'Recommend Crop: {output[0]}')
    
    except Exception as e:
        return f'Error: {e}'


@app.route('/predict_csv', methods=['POST'])
def predict_csv():
    try:
        file = request.files['file']

        if file.filename=='':
            return 'No file selected'
        
        df = pd.read_csv(file)

        expected_cols = ['N','P','K','temperature','humidity','ph','rainfall']

        if not all(col in df.columns for col in expected_cols):
            return "CSV must contain columns: " + ", ".join(expected_cols)
        
        predictions = model.predict(df)
        results = encoder.inverse_transform(predictions)

        # add result column
        df['Recommend Crop'] = results

        #save file
        output_path = 'output.csv'
        df.to_csv(output_path, index=False)

        return render_template('index.html', csv_result='CSV processed successfully! Check output.csv')
    
    except Exception as e:
        return f'Error: {e}'

if __name__ =='__main__':
    app.run(debug=True)