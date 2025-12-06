# model.py
import streamlit as st
from transformers import pipeline
from configs import MODEL_NAME, LABEL_MAPPING

# Sử dụng @st.cache_resource để model chỉ load 1 lần duy nhất khi chạy app
# Giúp ứng dụng không bị chậm ở các lần thao tác sau
@st.cache_resource
def load_classifier():
    print("Đang tải model Transformer...")
    return pipeline("sentiment-analysis", model=MODEL_NAME)

def predict_sentiment(text, classifier):
    """
    Dự đoán cảm xúc và trả về nhãn đã được map đúng yêu cầu.
    """
    # Gọi model
    result = classifier(text)[0]
    
    raw_label = result['label']
    score = result['score']
    
    # Chuyển đổi nhãn (Ví dụ: POS -> POSITIVE)
    final_label = LABEL_MAPPING.get(raw_label, raw_label)
    
    return final_label, score