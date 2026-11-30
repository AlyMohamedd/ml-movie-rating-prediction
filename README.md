# Movie Rating Prediction (Machine Learning Project)

A multi-phase machine learning project that predicts a movie's rating category (`vote_average_category`) from its metadata, then serves the trained model through a small web app.

## Phases

### Phase 2
- `phase2/Phase2.ipynb` and `phase2/Project Phase 2 Report.pdf`: the Phase 2 notebook and written report

### Data preparation and modelling (notebooks in the repo root)
- `Project.ipynb`, `Project (1).ipynb`: exploration and first models
- `final.ipynb`: the final pipeline
  - keep the relevant columns (budget, genres, spoken languages, popularity, production countries, release date, revenue, runtime, vote count, and others)
  - handle missing values and keep only released movies
  - log-transform skewed features and scale numeric features
  - one-hot encode genres, languages and countries
  - train an XGBoost classifier with `GridSearchCV`
  - save the model with `joblib`
- `Client.ipynb`: preprocessing used for client-side prediction
- `Phase 3 Report.pdf`: written report

### Deployment (`phase5/`)
- `server/server/server.py`: Flask API with a `POST /predict` endpoint that takes 13 raw features, applies the same scaling and encoding (`scale.py`) and returns the model's prediction
- `client/client/`: Flask app serving a web page (`index.html`, `script.js`) that sends movie details to the API
- `Phase 5.pdf`: written report
- `Video.mp4`: demo video of the web app

## Data

The datasets are in `data/`, gzipped because GitHub rejects files over 100 MB:

- `data/moviess.csv.gz`: the raw movie metadata (semicolon-separated, about 134 MB uncompressed)
- `data/combined_dataset.csv.gz`: the preprocessed, encoded dataset (about 250 MB uncompressed)

The notebooks read plain `.csv` files next to them, so unzip them first (PowerShell or any shell with `gunzip`):

```bash
gunzip -k data/moviess.csv.gz data/combined_dataset.csv.gz
mv data/*.csv .
```

## Run the web app

```bash
pip install flask flask-cors pandas numpy scikit-learn xgboost
python phase5/server/server/server.py   # API on port 5001
python phase5/client/client/client.py   # UI on port 5000
```

The server and client contain hardcoded Windows paths (`C:\Users\...`). Update them to your own paths before running.
