import pandas as pd

def engineer_features(df):
    # Grand Total
    df["grand_total_inr"] = df["Total Value (INR)"] + df["Duty Paid (INR)"]
    
    # Category & Sub-Category
    def assign_category(row):
        desc = f"{row.get('Goods Description', '')} {row.get('HSN Description', '')}".upper()
        if "GLASS" in desc:
            return "Glass"
        if "WOOD" in desc or "WOODEN" in desc:
            return "Wooden"
        if "STEEL" in desc:
            return "Steel"
        return "Others"
    
    def assign_subcategory(row):
        cat = row["category"]
        desc = f"{row.get('Goods Description', '')} {row.get('HSN Description', '')}".upper()
        if cat == "Glass" and "BOROSILICATE" in desc:
            return "Borosilicate"
        if cat == "Wooden" and "SPOON" in desc:
            return "Spoon"
        return "Others"
    
    df["category"] = df.apply(assign_category, axis=1)
    df["sub_category"] = df.apply(assign_subcategory, axis=1)
    
    # Landed Cost Per Unit
    df["landed_cost_per_unit"] = df.apply(
        lambda row: row["grand_total_inr"] / row["Quantity"] if row["Quantity"] > 0 else None, axis=1
    )
    
    return df

if __name__ == "__main__":
    df = pd.read_csv("data/processed/trade_parsed.csv")
    df = engineer_features(df)
    df.to_csv("data/processed/trade_cleaned.csv", index=False)