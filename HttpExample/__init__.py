import azure.functions as func
import numpy as np
import json

def main(req: func.HttpRequest) -> func.HttpResponse:
    values_param = req.params.get("values")

    if not values_param:
        return func.HttpResponse(
            json.dumps({"error": "Please provide values as ?values=1,2,3"}),
            status_code=400,
            mimetype="application/json"
        )

    try:
        values = [float(v) for v in values_param.split(",")]
        mean_value = float(np.mean(values))
    except Exception:
        return func.HttpResponse(
            json.dumps({"error": "Invalid numeric values"}),
            status_code=400,
            mimetype="application/json"
        )

    return func.HttpResponse(
        json.dumps({"mean": mean_value}),
        status_code=200,
        mimetype="application/json"
    )
