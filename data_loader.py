import pandas as pd

class DataLoader:
    def __init__(self):
        self.df=None

    def load_csv(self,path):
        self.df = pd.read_csv(path,encoding="latin1")
        print("file load shod")
        return self.df

    def validate_schema(self):
        # بررسی سریع تعداد ستون‌ها و ردیف‌ها
        print("tedad satr ha:",len(self.df))
        print("soton ha:",self.df.columns.tolist())

    def get_raw_df(self):
        return self.df