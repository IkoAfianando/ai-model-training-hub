# AI Model Training Hub

This project is a hub for simple AI model training, including anomaly detection and time-series prediction for factory sensor data.

## Project Structure

- `src/data/generate_data.py`: Script to generate synthetic factory sensor data.
- `src/models/train_anomaly_detector.py`: Script to train anomaly detection model using Isolation Forest.
- `src/models/train_ts_predictor.py`: Script to train time-series prediction model using Random Forest.
- `src/models/run_inference.py`: Script to run inference on trained models.
- `data/`: Folder to store data (will be populated after data generation).
- `models/`: Folder to store trained models (will be populated after training).

## How to Run

### Using Docker (Recommended)

1. Build and run the container:
   ```bash
   docker-compose up --build
   ```

2. Enter the container:
   ```bash
   docker-compose exec ml-toolbox bash
   ```

3. Run scripts inside the container:
   - Generate data: `python src/data/generate_data.py`
   - Train anomaly detector: `python src/models/train_anomaly_detector.py`
   - Train TS predictor: `python src/models/train_ts_predictor.py`
   - Run inference: `python src/models/run_inference.py`

### Without Docker

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Run scripts:
   - Generate data: `python src/data/generate_data.py`
   - Train anomaly detector: `python src/models/train_anomaly_detector.py`
   - Train TS predictor: `python src/models/train_ts_predictor.py`
   - Run inference: `python src/models/run_inference.py`

## Advice and Enhancements

- **Logging**: Add logging to track execution and errors.
- **Configuration**: Use a config file (e.g., YAML) for model parameters.
- **Error Handling**: Add try-except blocks in scripts to handle errors.
- **Testing**: Add unit tests for main functions.
- **API**: Create an API using Flask or FastAPI for real-time inference.
- **Dashboard**: Add a dashboard with Streamlit for data visualization and prediction results.
- **Data Validation**: Add data validation before training.
- **Model Evaluation**: Use cross-validation and more comprehensive metrics.
- **Scalability**: Consider using Dask or Spark for large data.
- **Security**: If deploying, ensure models are not vulnerable to adversarial attacks.
