import os
from src.data_extraction import DataExtraction, CrackTimeCalculator

# logging
from src.logger import get_logger
logger = get_logger("use_data_extraction", "data_extraction.log")


# Create folder & URL
os.makedirs('data/raw', exist_ok=True)
url = "https://lucidar.me/en/security/list-of-100000-most-common-passwords/"
logger.info(f'URL of 100k passwords site: {url}')


# Get 100k dataset
df = DataExtraction().get_dataset(url)
df.to_csv("data/raw/passwords_dataset.csv", index=False)
logger.info(f'successfully web scraped, {df.shape}')


# Save 10 dataset with Time to crack
time_calculator = CrackTimeCalculator()
chunk = 10000

for i in range(10):
    df_new = df.iloc[i * chunk:(i + 1) * chunk].copy()
    df_new["time_to_crack"] = df_new["password"].map(lambda p: time_calculator.format_for_csv(str(p)))
    df_new.to_csv(f"data/raw/passwords_list_{i + 1}.csv", index=False)
    logger.info(f'dataset passwords_list_{i + 1}.csv saved')