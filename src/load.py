import pandas as pd
import yaml
import os
from sqlalchemy import create_engine, text
from logger import setup_logger

class DataLoader:
    """
    Veriyi veritabanına yükler (Load)
    """
    
    def __init__(self, config_path="config/config.yaml"):
        self.logger = setup_logger()
        self.config = self._load_config(config_path)
        self.engine = None
        
    def _load_config(self, config_path):
        """Config dosyasını oku"""
        with open(config_path, 'r', encoding='utf-8') as file:
            return yaml.safe_load(file)
    
    def _create_engine(self):
        """SQLite veritabanı bağlantısı oluştur"""
        db_path = self.config['paths']['database']
        
        # database klasörünü oluştur
        os.makedirs(os.path.dirname(db_path), exist_ok=True)
        
        self.engine = create_engine(f'sqlite:///{db_path}')
        self.logger.info(f"🔌 Veritabanı bağlantısı oluşturuldu: {db_path}")
        
    def load_data(self, df):
        """
        DataFrame'i veritabanına yükler
        """
        try:
            self.logger.info("💾 Veri veritabanına yükleniyor...")
            
            if self.engine is None:
                self._create_engine()
            
            table_name = self.config['database']['table_name']
            
            # Veritabanına yükle
            df.to_sql(
                name=table_name,
                con=self.engine,
                if_exists='replace',  # Tablo varsa üzerine yaz
                index=False
            )
            
            self.logger.info(f"✅ {len(df)} satır '{table_name}' tablosuna yüklendi")
            
            # Doğrulama
            self._verify_load(table_name)
            
        except Exception as e:
            self.logger.error(f"❌ Veri yükleme hatası: {str(e)}")
            raise
    
    def _verify_load(self, table_name):
        """Yüklemenin doğru olduğunu kontrol et"""
        try:
            with self.engine.connect() as conn:
                result = conn.execute(text(f"SELECT COUNT(*) FROM {table_name}"))
                count = result.fetchone()[0]
                self.logger.info(f"✅ Doğrulama: Veritabanında {count} satır var")
                
                # İlk 3 satırı göster
                result = conn.execute(text(f"SELECT * FROM {table_name} LIMIT 3"))
                rows = result.fetchall()
                self.logger.info(f"📊 İlk 3 satır başarıyla okundu")
                
        except Exception as e:
            self.logger.error(f"❌ Doğrulama hatası: {str(e)}")
    
    def save_processed_csv(self, df):
        """İşlenmiş veriyi CSV olarak da kaydet"""
        try:
            processed_path = self.config['paths']['processed_data']
            
            # processed klasörünü oluştur
            os.makedirs(os.path.dirname(processed_path), exist_ok=True)
            
            df.to_csv(processed_path, index=False)
            self.logger.info(f"💾 İşlenmiş veri CSV olarak kaydedildi: {processed_path}")
        except Exception as e:
            self.logger.error(f"❌ CSV kaydetme hatası: {str(e)}")

# Test
if __name__ == "__main__":
    from extract import DataExtractor
    from transform import DataTransformer
    
    # Extract
    extractor = DataExtractor()
    df = extractor.extract_data()
    
    # Transform
    transformer = DataTransformer()
    df_transformed = transformer.transform_data(df)
    
    # Load
    loader = DataLoader()
    loader.load_data(df_transformed)
    loader.save_processed_csv(df_transformed)
    
    print("\n" + "="*50)
    print("ETL PİPELINE TAMAMLANDI! 🎉")
    print("="*50)
    print("✅ Extract: CSV okundu")
    print("✅ Transform: Veri dönüştürüldü")
    print("✅ Load: Veritabanına yüklendi")
    print("\nVeritabanı: database/stocks.db")
    print("İşlenmiş CSV: data/processed/nvda_processed.csv")