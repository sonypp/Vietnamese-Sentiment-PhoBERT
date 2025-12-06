# configs.py

# Tên model trên Hugging Face
# Model này đã được fine-tune cho tác vụ sentiment tiếng Việt
MODEL_NAME = "wonrax/phobert-base-vietnamese-sentiment"

# Tên file cơ sở dữ liệu
DB_NAME = "history.db"

# Mapping nhãn từ model sang yêu cầu đề bài
LABEL_MAPPING = {
    "POS": "POSITIVE",
    "NEU": "NEUTRAL",
    "NEG": "NEGATIVE"
}