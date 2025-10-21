import logging
import os
from datetime import datetime

def setup_logger(log_file="logs/etl_pipeline.log"):
    """
    ETL pipeline için logger oluşturur
    """
    # logs klasörünü oluştur
    os.makedirs(os.path.dirname(log_file), exist_ok=True)
    
    # Logger yapılandırması
    logger = logging.getLogger('ETL_Pipeline')
    logger.setLevel(logging.INFO)
    
    # Dosya handler
    file_handler = logging.FileHandler(log_file, encoding='utf-8')
    file_handler.setLevel(logging.INFO)
    
    # Console handler
    console_handler = logging.StreamHandler()
    console_handler.setLevel(logging.INFO)
    
    # Format
    formatter = logging.Formatter(
        '%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        datefmt='%Y-%m-%d %H:%M:%S'
    )
    
    file_handler.setFormatter(formatter)
    console_handler.setFormatter(formatter)
    
    # Handler'ları ekle
    if not logger.handlers:
        logger.addHandler(file_handler)
        logger.addHandler(console_handler)
    
    return logger

# Test
if __name__ == "__main__":
    logger = setup_logger()
    logger.info("✅ Logger başarıyla oluşturuldu!")
    logger.info("Test mesajı - ETL Pipeline hazır")