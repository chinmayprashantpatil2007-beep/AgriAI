from fastapi import FastAPI

app = FastAPI()

OPT_N, OPT_P, OPT_K = 120, 60, 40

@app.post("/recommend")
def recommend(data: dict):

    soil_n = data["soil_n"]
    soil_p = data["soil_p"]
    soil_k = data["soil_k"]
    moisture = data["moisture"]

    req_n = max(0, OPT_N - soil_n)
    req_p = max(0, OPT_P - soil_p)
    req_k = max(0, OPT_K - soil_k)

    urea = req_n / 0.46
    dap = req_p / 0.46
    mop = req_k / 0.6

    if moisture < 30:
        pest = "Low pest risk — no pesticide."
    elif moisture <= 60:
        pest = "Medium pest risk — preventive spray."
    else:
        pest = "High pest risk — full pesticide dose."

    return {
        "urea_kg_per_ha": round(urea, 2),
        "dap_kg_per_ha": round(dap, 2),
        "mop_kg_per_ha": round(mop, 2),
        "pesticide_recommendation": pest
    }
