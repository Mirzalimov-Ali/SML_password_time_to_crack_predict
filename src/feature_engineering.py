from src.logger import get_logger

logger = get_logger("feature_engineering", "feature_engineering.log")

class FeatureCreation:
    def __init__(self, df):
        self.df = df.copy()
        logger.info(f"FeatureCreation initialized with dataset shape: {self.df.shape}")

    def create_features(self):
        try:
            self.df['length'] = self.df['password'].str.len()

            self.df['upper_count'] = self.df['password'].str.count(r'[A-Z]')
            self.df['lower_count'] = self.df['password'].str.count(r'[a-z]')
            self.df['vowel_count'] = self.df['password'].str.count(r'[aeiouAEIOU]')
            self.df['number_count'] = self.df['password'].str.count(r'\d')
            self.df['symbol_count'] = self.df['password'].str.count(r'[^a-zA-Z0-9]')
            self.df['text_count'] = self.df['password'].str.count(r'[a-zA-Z]')

            self.df['has_upper'] = (self.df['upper_count'] > 0).map({True: 'Yes', False: 'No'})
            self.df['has_lower'] = (self.df['lower_count'] > 0).map({True: 'Yes', False: 'No'})
            self.df['has_vowel'] = (self.df['vowel_count'] > 0).map({True: 'Yes', False: 'No'})
            self.df['has_number'] = (self.df['number_count'] > 0).map({True: 'Yes', False: 'No'})
            self.df['has_symbol'] = (self.df['symbol_count'] > 0).map({True: 'Yes', False: 'No'})
            self.df['has_text'] = (self.df['text_count'] > 0).map({True: 'Yes', False: 'No'})

            logger.info(f"All password features created. Dataset shape now: {self.df.shape}")
            return self

        except Exception as e:
            logger.error(f"Error in create_features: {e}")

    def getDataset(self):
        return self.df
    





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