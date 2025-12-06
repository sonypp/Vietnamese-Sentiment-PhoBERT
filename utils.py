# utils.py
from underthesea import word_tokenize

def preprocess_text(text):
    """
    Chuẩn hóa câu tiếng Việt: chuyển thường, tách từ bằng Underthesea, xử lý viết tắt.
    """
    if not text:
        return ""
        
    # 1. Chuyển thành chữ thường
    text = text.lower().strip()
    
    # 2. Tách từ bằng Underthesea (Giúp AI hiểu cụm từ tốt hơn)
    # Ví dụ: "thích quá" -> ["thích", "quá"] thay vì tách sai ngữ cảnh
    words = word_tokenize(text)
    
    # 3. Xử lý từ viết tắt
    # Dictionary thay thế từ viết tắt phổ biến
    replacements = {
        "rat": "rất", 
        "ko": "không", 
        "k": "không", 
        "dc": "được", 
        "ok": "tốt", 
        "bt": "bình thường",
        "cam on": "cảm ơn"
    }
    
    fixed_words = [replacements.get(w, w) for w in words]
    
    # Ghép lại thành câu
    return " ".join(fixed_words)