from flask import Flask, render_template, request
import pickle
import pandas as pd

app = Flask(__name__)

# Load the trained model
model = pickle.load(open("LinearRegressionModel.pkl", "rb"))

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    if request.method == 'POST':
        name = request.form['name']
        company = request.form['company']
        year = int(request.form['year'])
        kms_driven = int(request.form['kms_driven'])
        fuel_type = request.form['fuel_type']

        # Create a DataFrame with user input
        input_data = pd.DataFrame([[name, company, year, kms_driven, fuel_type]],
                                   columns=['name', 'company', 'year', 'kms_driven', 'fuel_type'])

        # Use the model to make predictions
        predicted_price = model.predict(input_data)

        return render_template('result.html', predicted_price=predicted_price[0])

if __name__ == '__main__':
    app.run(debug=True)
