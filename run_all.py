#!/usr/bin/env python3

import subprocess
import sys
import os

def run_command(command, description):
    print(f"\n--- {description} ---")
    try:
        result = subprocess.run(command, shell=True, check=True, capture_output=True, text=True)
        print(result.stdout)
    except subprocess.CalledProcessError as e:
        print(f"Error: {e}")
        print(e.stderr)
        sys.exit(1)

def main():
    os.chdir(os.path.dirname(os.path.abspath(__file__)))

    run_command("python src/data/generate_data.py", "Generating Data")

    run_command("python src/models/train_anomaly_detector.py", "Training Anomaly Detector")

    run_command("python src/models/train_ts_predictor.py", "Training Time-Series Predictor")

    run_command("python src/models/run_inference.py", "Running Inference")

    print("\n--- All steps completed successfully! ---")

if __name__ == "__main__":
    main()
