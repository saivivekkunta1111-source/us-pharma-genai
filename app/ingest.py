import pandas as pd

def load_structured_data():
    rx = pd.read_csv("data/rx_claims.csv")
    formulary = pd.read_csv("data/formulary.csv")

    docs = []

    for _, row in rx.iterrows():
        docs.append(
            f"Territory {row['territory']} had {row['rx_count']} prescriptions "
            f"for {row['brand']} in {row['month']}."
        )

    for _, row in formulary.iterrows():
        docs.append(
            f"{row['brand']} was {row['status']} under {row['payer']} "
            f"effective {row['effective_date']}."
        )

    return docs


def load_unstructured_data():
    with open("data/payer_note.txt", "r", encoding="utf-8") as f:
        return [f.read()]