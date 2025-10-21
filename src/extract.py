import pandas as pd
import yaml
from logger import setup_logger

class DataExtractor:
    """
    CSV dosyasından veri çeker (Extract)
    """
    
    def __init__(self, config_path="config/config.yaml"):
        self.logger = setup_logger()
        self.config = self._load_config(config_path)
        
    def _load_config(self, config_path):
        """Config dosyasını oku"""
        with open(config_path, 'r', encoding='utf-8') as file:
            return yaml.safe_load(file)
    
    def extract_data(self):
        """
        CSV dosyasını okur ve DataFrame döner
        """
        try:
            raw_data_path = self.config['paths']['raw_data']
            self.logger.info(f"📂 Veri okunuyor: {raw_data_path}")
            
            # CSV'yi oku
            df = pd.read_csv(raw_data_path)
            
            self.logger.info(f"✅ Veri başarıyla okundu: {len(df)} satır, {len(df.columns)} sütun")
            self.logger.info(f"📊 Sütunlar: {list(df.columns)}")
            self.logger.info(f"📅 Tarih aralığı: {df['Date'].min()} → {df['Date'].max()}")
            
            return df
            
        except FileNotFoundError:
            self.logger.error(f"❌ Dosya bulunamadı: {raw_data_path}")
            raise
        except Exception as e:
            self.logger.error(f"❌ Veri okuma hatası: {str(e)}")
            raise

# Test
if __name__ == "__main__":
    extractor = DataExtractor()
    df = extractor.extract_data()
    
    print("\n" + "="*50)
    print("İLK 5 SATIR:")
    print("="*50)
    print(df.head())
    print("\n" + "="*50)
    print("VERİ BİLGİLERİ:")
    print("="*50)
    print(df.info())