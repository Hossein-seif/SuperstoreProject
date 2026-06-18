import pandas as pd

class DataCleaner:
    def __init__(self,df):
        self.df = df

    def clean(self):
        self.df = self.df.drop_duplicates()
        
        #تبدیل تاریخ‌ها به فرمت درست
        self.df["Order Date"] = pd.to_datetime(self.df["Order Date"], dayfirst=True)
        self.df["Ship Date"] = pd.to_datetime(self.df["Ship Date"], dayfirst=True)
        
        print("dade ha tamiz shodand")
        return self.df