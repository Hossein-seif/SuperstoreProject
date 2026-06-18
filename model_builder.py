from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression

class ModelBuilder:
    def __init__(self, df):
        self.df = df

    def run_regression(self):
        X = self.df[["Quantity", "Discount"]]
        y = self.df["Sales"]
        X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
        
        model = LinearRegression()
        model.fit(X_train, y_train)
        print("رگرسیون اجرا شد: ضریب =", model.coef_)
        return model