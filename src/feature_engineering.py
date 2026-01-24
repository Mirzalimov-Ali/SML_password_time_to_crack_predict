import pandas as pd
from sklearn.base import BaseEstimator, TransformerMixin
from src.logger import get_logger

logger = get_logger("feature_engineering", "feature_engineering.log")

class FeatureEngineering(BaseEstimator, TransformerMixin):
    def __init__(self, password_col="password"):
        self.password_col = password_col

    def fit(self, X, y=None):
        return self

    def transform(self, X):
        logger.info("Creating password features...")
        X = X.copy()

        if self.password_col not in X.columns:
            raise ValueError(f"Column '{self.password_col}' not found in input data")

        pwd = X[self.password_col].astype(str)

        X["pwd_length"] = pwd.str.len()

        X["pwd_upper_count"] = pwd.str.count(r"[A-Z]")
        X["pwd_lower_count"] = pwd.str.count(r"[a-z]")
        X["pwd_vowel_count"] = pwd.str.count(r"[aeiouAEIOU]")
        X["pwd_number_count"] = pwd.str.count(r"\d")
        X["pwd_symbol_count"] = pwd.str.count(r"[^a-zA-Z0-9]")
        X["pwd_text_count"] = pwd.str.count(r"[a-zA-Z]")

        X["pwd_has_upper"] = (X["pwd_upper_count"] > 0).astype(int)
        X["pwd_has_lower"] = (X["pwd_lower_count"] > 0).astype(int)
        X["pwd_has_vowel"] = (X["pwd_vowel_count"] > 0).astype(int)
        X["pwd_has_number"] = (X["pwd_number_count"] > 0).astype(int)
        X["pwd_has_symbol"] = (X["pwd_symbol_count"] > 0).astype(int)
        X["pwd_has_text"] = (X["pwd_text_count"] > 0).astype(int)

        length = X["pwd_length"].replace(0, 1)

        X["pwd_upper_ratio"] = X["pwd_upper_count"] / length
        X["pwd_lower_ratio"] = X["pwd_lower_count"] / length
        X["pwd_number_ratio"] = X["pwd_number_count"] / length
        X["pwd_symbol_ratio"] = X["pwd_symbol_count"] / length

        logger.info("Password feature engineering completed")
        return X

    def __getstate__(self):
        state = self.__dict__.copy()
        if "logger" in state:
            del state["logger"]
        return state
    

class FeatureSelection:
    def __init__(self, df, target):
        self.df = df.copy()
        self.target = target
    
    def filter_by_correlation(self):
        corr = self.df.corr()[self.target].abs()
        selected_features = corr[corr >= 0.02].index.tolist()

        if self.target in selected_features:
            selected_features.remove(self.target)

        self.selected_features = selected_features
        return self
    
    def get_selected_features(self):
        return self.selected_features