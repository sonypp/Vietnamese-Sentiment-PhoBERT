# database.py
import sqlite3
import pandas as pd
import datetime
from configs import DB_NAME

def init_db():
    """Khởi tạo bảng sentiments với thêm cột score."""
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    # Thêm trường score (kiểu REAL - số thực)
    c.execute('''
        CREATE TABLE IF NOT EXISTS sentiments (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            text TEXT,
            sentiment TEXT,
            score REAL, 
            timestamp DATETIME
        )
    ''')
    conn.commit()
    conn.close()

def save_to_db(text, sentiment, score):
    """Lưu kết quả phân loại kèm độ chính xác."""
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    # Insert thêm score
    c.execute('INSERT INTO sentiments (text, sentiment, score, timestamp) VALUES (?, ?, ?, ?)', 
              (text, sentiment, score, datetime.datetime.now()))
    conn.commit()
    conn.close()

def load_history():
    """Lấy lịch sử để hiển thị."""
    conn = sqlite3.connect(DB_NAME)
    # Lấy thêm cột score và đổi tên cột hiển thị cho đẹp
    query = """
        SELECT text as 'Nội dung', 
               sentiment as 'Cảm xúc', 
               score as 'Độ tin cậy', 
               timestamp as 'Thời gian' 
        FROM sentiments 
        ORDER BY timestamp DESC LIMIT 50
    """
    df = pd.read_sql_query(query, conn)
    conn.close()
    return df