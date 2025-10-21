import pandas as pd
import yaml
from logger import setup_logger

class DataTransformer:
    """
    Veriyi temizler ve teknik göstergeler ekler (Transform)
    """
    
    def __init__(self, config_path="config/config.yaml"):
        self.logger = setup_logger()
        self.config = self._load_config(config_path)
        
    def _load_config(self, config_path):
        """Config dosyasını oku"""
        with open(config_path, 'r', encoding='utf-8') as file:
            return yaml.safe_load(file)
    
    def transform_data(self, df):
        """
        Veriyi dönüştürür ve yeni sütunlar ekler
        """
        self.logger.info("🔄 Veri dönüştürme başlıyor...")
        
        df = df.copy()
        
        # 1. Tarih sütununu datetime'a çevir
        df['Date'] = pd.to_datetime(df['Date'])
        self.logger.info("✅ Tarih formatı düzeltildi")
        
        # 2. Data Quality Checks
        df = self._quality_checks(df)
        
        # 3. Teknik göstergeler ekle
        df = self._add_technical_indicators(df)
        
        # 4. Tarihe göre sırala
        df = df.sort_values('Date').reset_index(drop=True)
        
        self.logger.info(f"✅ Dönüştürme tamamlandı: {len(df)} satır, {len(df.columns)} sütun")
        
        return df
    
    def _quality_checks(self, df):
        """Veri kalitesi kontrolleri"""
        self.logger.info("🔍 Veri kalitesi kontrol ediliyor...")
        
        # Null kontrolü
        if self.config['data_quality']['check_nulls']:
            null_counts = df.isnull().sum()
            if null_counts.sum() > 0:
                self.logger.warning(f"⚠️ Null değerler bulundu:\n{null_counts[null_counts > 0]}")
                df = df.dropna()
                self.logger.info(f"✅ Null satırlar silindi. Kalan: {len(df)} satır")
        
        # Duplicate kontrolü
        if self.config['data_quality']['check_duplicates']:
            duplicates = df.duplicated(subset=['Date']).sum()
            if duplicates > 0:
                self.logger.warning(f"⚠️ {duplicates} adet tekrar eden tarih bulundu")
                df = df.drop_duplicates(subset=['Date'], keep='first')
                self.logger.info(f"✅ Duplike satırlar silindi")
        
        # Minimum hacim kontrolü
        min_volume = self.config['data_quality']['min_volume']
        low_volume = (df['Volume'] < min_volume).sum()
        if low_volume > 0:
            self.logger.warning(f"⚠️ {low_volume} satırda hacim {min_volume}'den düşük")
        
        return df
    
    def _add_technical_indicators(self, df):
        """Teknik göstergeler ekle"""
        self.logger.info("📊 Teknik göstergeler hesaplanıyor...")
        
        # Günlük getiri (Daily Return)
        if self.config['technical_indicators']['calculate_returns']:
            df['Daily_Return'] = df['Close'].pct_change() * 100
            self.logger.info("✅ Günlük getiri hesaplandı")
        
        # Hareketli ortalamalar (SMA - Simple Moving Average)
        for period in self.config['technical_indicators']['sma_periods']:
            df[f'SMA_{period}'] = df['Close'].rolling(window=period).mean()
            self.logger.info(f"✅ SMA_{period} hesaplandı")
        
        # Volatilite (20 günlük)
        if self.config['technical_indicators']['calculate_returns']:
            df['Volatility_20'] = df['Daily_Return'].rolling(window=20).std()
            self.logger.info("✅ Volatilite hesaplandı")
        
        # Fiyat değişimi
        df['Price_Change'] = df['Close'] - df['Open']
        df['Price_Change_Pct'] = (df['Price_Change'] / df['Open']) * 100
        
        return df

# Test
if __name__ == "__main__":
    from extract import DataExtractor
    
    # Veriyi çek
    extractor = DataExtractor()
    df = extractor.extract_data()
    
    # Dönüştür
    transformer = DataTransformer()
    df_transformed = transformer.transform_data(df)
    
    print("\n" + "="*50)
    print("DÖNÜŞTÜRÜLMÜŞ VERİ - İLK 10 SATIR:")
    print("="*50)
    print(df_transformed.head(10))
    print("\n" + "="*50)
    print("YENİ SÜTUNLAR:")
    print("="*50)
    print(df_transformed.columns.tolist())