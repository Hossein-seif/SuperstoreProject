import pandas as pd

class FeatureEngineer:
    def __init__(self, df):
        self.df = df.copy()

    def engineer(self):
        self.df["Month"] = pd.to_datetime(self.df["Order Date"]).dt.month
        self.df["Year"] = pd.to_datetime(self.df["Order Date"]).dt.year
        self.df["Profit Margin"] = self.df["Profit"] / (self.df["Sales"] + 1)
        
        print("vighegi hay jadid sakhte shodand")
        return self.df