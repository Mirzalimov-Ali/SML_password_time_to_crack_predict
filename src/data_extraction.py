import pandas as pd
import requests, re
from urllib.parse import urljoin
import math
from src.logger import get_logger

logger = get_logger('data_extraction', 'data_extraction.log')


class DataExtraction:
    def __init__(self):
        pass

    def get_dataset(self, url):
        try:
            if not url:
                logger.error('URL not found!')
                raise ValueError("URL not found")
            
            logger.info(f"Start scraping from: {url}")

            req = requests.get(url, headers={"User-Agent": "Mozilla/5.0"})

            txt = re.search(r'href=["\']([^"\']+\.txt)["\']', req.text)
            if not txt:
                logger.error('.txt file not found!')
                raise ValueError(".txt file not found")

            txt_url = urljoin(url, txt.group(1))
            txt_file = requests.get(txt_url, headers={"User-Agent": "Mozilla/5.0"})

            passwords = [pwd.strip() for pwd in txt_file.text.splitlines() if pwd.strip()]
            self.df = pd.DataFrame({"id": range(1, len(passwords) + 1), "password": passwords})

            logger.info(f"Extracted {len(self.df)} passwords")
            return self.df

        except Exception as e:
            logger.error(f"Error extracting dataset: {e}")



class CrackTimeCalculator:
    def __init__(self):
        pass

    GPS = 1e10 # 10 billion guesses per second
    LIMIT = 1e12 # 1 trillion limit

    def pool(self, pw):
        try:
            p = 0
            if any(i.islower() for i in pw): p += 26
            if any(i.isupper() for i in pw): p += 26
            if any(i.isdigit() for i in pw): p += 10
            if any(not i.isalnum() for i in pw): p += 32
            return max(p, 1)
        except Exception as e:
            logger.error(f'Error in pool() for password "{pw}": {e}')

    def raw_seconds(self, pw):
        try:
            length = len(pw)
            ln = length * math.log(self.pool(pw)) - math.log(self.GPS)
            sec = math.exp(ln) if ln < 700 else self.LIMIT
            sec = min(sec, self.LIMIT)
            return sec
        except Exception as e:
            logger.error(f'Error in raw_seconds() for password "{pw}": {e}')

    def format_for_csv(self, pw):
        try:
            sec_final = int(round(self.raw_seconds(pw)))

            return sec_final
        except Exception as e:
            logger.error(f'Error in format_for_csv() for password "{pw}": {e}')
