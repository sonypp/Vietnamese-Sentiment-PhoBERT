# Vietnamese Sentiment Assistant (Trợ lý Phân loại Cảm xúc Tiếng Việt)

Ứng dụng phân loại cảm xúc văn bản tiếng Việt sử dụng mô hình Transformer (PhoBERT) và giao diện Streamlit.

## 1. Yêu cầu hệ thống
- Python 3.8+
- RAM: Tối thiểu 4GB
- Ổ cứng: Trống 2GB

## 2. Cài đặt
Bước 1: Clone hoặc giải nén source code.
Bước 2: Cài đặt các thư viện phụ thuộc:
   pip install -r requirements.txt

(Lưu ý: Nếu gặp lỗi c10.dll trên Windows, vui lòng cài đặt Microsoft Visual C++ Redistributable).

## 3. Chạy ứng dụng
Mở terminal tại thư mục dự án và chạy lệnh:
   streamlit run app.py

## 4. Công nghệ sử dụng
- Model: wonrax/phobert-base-vietnamese-sentiment
- NLP Library: Hugging Face Transformers, Underthesea
- App Framework: Streamlit
- Database: SQLite3