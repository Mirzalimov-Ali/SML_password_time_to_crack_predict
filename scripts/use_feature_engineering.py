import pandas as pd
from src.logger import get_logger
from src.feature_engineering import FeatureCreation
import os

logger = get_logger('use_feature_engineering', 'feature_engineering.log')

df = pd.read_csv('data/filledMissingValues/missing_values_filled_dataset.csv')
logger.info(f'dataset loaded with shape: {df.shape}')

fc = FeatureCreation(df)
df = fc.create_features().getDataset()
logger.info(f'new features added')


# save dataset
output_folder = 'data/engineered'
os.makedirs('data/engineered', exist_ok=True)

output_path = os.path.join(output_folder, 'engineered_dataset.csv')
logger.info(f'file created to path: {output_path}')

df.to_csv(output_path, index=False)

print(df.head(10))