from mlflow.tracking import MlflowClient

databases = [
    "sqlite:///C:/MLOps/P06-mlflow/work/mlflow.db",
    "sqlite:///C:/MLOps/P06-mlflow/mlflow.db",
    "sqlite:///C:/MLOps/P07-serving/mlflow.db",
]

for uri in databases:
    print("\n" + "=" * 60)
    print("DATABASE:", uri)
    try:
        client = MlflowClient(tracking_uri=uri)

        try:
            models = client.search_registered_models()
            print("REGISTERED MODELS:")
            for m in models:
                print("Model:", m.name)
                for v in m.latest_versions:
                    print("  Version:", v.version,
                          "| Stage:", v.current_stage,
                          "| Run ID:", v.run_id)
        except Exception as e:
            print("Registry:", e)

        for exp in client.search_experiments():
            runs = client.search_runs(
                experiment_ids=[exp.experiment_id],
                max_results=20
            )
            for r in runs:
                print(
                    "Experiment:", exp.name,
                    "| Run:", r.info.run_id,
                    "| Name:", r.data.tags.get("mlflow.runName"),
                    "| Metrics:", r.data.metrics,
                    "| Artifacts:", r.info.artifact_uri
                )
    except Exception as e:
        print("DATABASE ERROR:", e)
