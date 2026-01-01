# src/mlflow_run.py
import mlflow

EXPERIMENT_NAME = "building_defect_detection_comparison"

def set_experiment():
    mlflow.set_experiment(EXPERIMENT_NAME)
    print(f"[+] MLflow experiment set: {EXPERIMENT_NAME}")

if __name__ == "__main__":
    set_experiment()
    print("Pour lancer l'UI : mlflow ui --backend-store-uri ./mlruns --port 7000")