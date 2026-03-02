import pandas as pd

def calculate_fees(data):

    funds_df = pd.DataFrame(data["funds"])

    funds_df["annual_fee"] = funds_df["market_value"] * (funds_df["mer"] / 100)

    total_fee = funds_df["annual_fee"].sum()
    total_value = funds_df["market_value"].sum()

    projection = project_growth(total_value, total_fee)

    return funds_df, total_fee, projection


def project_growth(initial, annual_fee, growth=0.06):

    years = [10, 20, 30]
    results = {}

    for y in years:
        future_with_current = initial * ((1 + growth - (annual_fee / initial)) ** y)
        future_with_ws = initial * ((1 + growth - 0.005) ** y)

        results[y] = {
            "current": future_with_current,
            "wealthsimple": future_with_ws
        }

    return results