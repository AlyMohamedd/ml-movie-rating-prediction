from flask import Flask, jsonify, request
import pickle
import pandas as pd
from flask_cors import CORS

import scale

app = Flask(__name__)
CORS(app)

@app.route('/predict', methods=['POST'])
def predict():
    try:
        data = request.get_json()
        #print(data)
        features = data.get("features")

        if len(features) != 13:
            return jsonify({"error": "Invalid number of features provided"}), 400
        col_names = [
        "budget", "genres", "spoken_languages", "popularity", "production_countries",
        "production_companies_number", "spoken_languages_number", "production_countries_number",
        "release_date", "revenue", "status", "runtime", "vote_count"
         ]
        features_df = pd.DataFrame([features], columns=col_names)
        print("Here ",features_df.shape)

        model = pickle.load(open(r'C:\Users\20109\Desktop\ML Project Phase 5\server\server\xgb_model.pkl', 'rb'))

        scaled_features = scale.main_scaler(features_df)
        print(f"scaled: {scaled_features.shape}")
        prediction = model.predict(scaled_features)
        
        prediction_list = prediction.tolist()
        print(f"Here {prediction_list}")

        return jsonify({"prediction": prediction_list})

    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True, port=5001)
