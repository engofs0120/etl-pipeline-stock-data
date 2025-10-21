"""
ETL Pipeline - Main Entry Point
NVIDIA Stock Data Pipeline
"""

import sys
import os

# src klasörünü Python path'e ekle
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from extract import DataExtractor
from transform import DataTransformer
from load import DataLoader
from logger import setup_logger

def main():
    """ETL Pipeline'ı çalıştır"""
    
    logger = setup_logger()
    
    logger.info("="*60)
    logger.info("🚀 ETL PIPELINE BAŞLIYOR")
    logger.info("="*60)
    
    try:
        # EXTRACT
        logger.info("\n📥 ADIM 1: EXTRACT (Veri Çekme)")
        extractor = DataExtractor()
        df_raw = extractor.extract_data()
        
        # TRANSFORM
        logger.info("\n🔄 ADIM 2: TRANSFORM (Veri Dönüştürme)")
        transformer = DataTransformer()
        df_transformed = transformer.transform_data(df_raw)
        
        # LOAD
        logger.info("\n💾 ADIM 3: LOAD (Veri Yükleme)")
        loader = DataLoader()
        loader.load_data(df_transformed)
        loader.save_processed_csv(df_transformed)
        
        # ÖZET
        logger.info("\n" + "="*60)
        logger.info("✅ ETL PIPELINE BAŞARIYLA TAMAMLANDI!")
        logger.info("="*60)
        logger.info(f"📊 İşlenen Satır: {len(df_transformed)}")
        logger.info(f"📊 Toplam Sütun: {len(df_transformed.columns)}")
        logger.info(f"📂 Veritabanı: database/stocks.db")
        logger.info(f"📂 İşlenmiş CSV: data/processed/nvda_processed.csv")
        logger.info(f"📂 Log Dosyası: logs/etl_pipeline.log")
        logger.info("="*60)
        
        return df_transformed
        
    except Exception as e:
        logger.error(f"\n❌ Pipeline Hatası: {str(e)}")
        raise

if __name__ == "__main__":
    main()