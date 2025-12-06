# app.py
import streamlit as st
import database
import utils
import model
import time

# 1. Cấu hình trang
st.set_page_config(page_title="Vietnamese Sentiment Assistant", page_icon="🤖")

# 2. Khởi tạo Database & Model
database.init_db()
classifier = model.load_classifier()

# 3. Giao diện Header
st.title("🤖 Trợ lý Phân loại Cảm xúc Tiếng Việt")
st.markdown("Sử dụng mô hình **Transformer (PhoBERT)** để phân tích cảm xúc văn bản.")
st.markdown("---")

# 4. Khu vực nhập liệu
col1, col2 = st.columns([3, 1])
with col1:
    user_input = st.text_input("Nhập câu tiếng Việt:", placeholder="Ví dụ: Hôm nay tôi rất vui")

# 5. Xử lý sự kiện nút bấm
if st.button("Phân loại cảm xúc", type="primary"):
    # Cắt khoảng trắng thừa đầu đuôi để kiểm tra chính xác
    text_check = user_input.strip() if user_input else ""
    
    if not text_check:
        st.warning("⚠️ Vui lòng nhập nội dung!") # Lỗi rỗng
    elif len(text_check) < 5:
        # Đáp ứng yêu cầu: Thông báo pop-up "Câu quá ngắn!"
        st.warning("⚠️ Câu quá ngắn! Vui lòng nhập đầy đủ câu (trên 5 ký tự).")
    elif text_check.isdigit():
        # Thêm xử lý: Nhập toàn số
        st.warning("⚠️ Vui lòng nhập văn bản, không nhập toàn số.")
    else:
        # --- NẾU HỢP LỆ MỚI CHẠY TIẾP ---
        # Bước 1: Tiền xử lý
        clean_text = utils.preprocess_text(user_input)
        
        # Bước 2: Phân loại
        with st.spinner('Đang phân tích...'):
            time.sleep(0.5) 
            # Hàm này trả về 2 giá trị: label và score
            label, score = model.predict_sentiment(clean_text, classifier)
            
        # Bước 3: Hiển thị kết quả
        st.success(f"Kết quả: **{label}**")
        # Format điểm số thành phần trăm cho dễ nhìn
        st.info(f"Độ tin cậy của model: **{score:.2%}**")
        
        output_dict = {
            "text": user_input,
            "sentiment": label,
            "confidence": score
        }
        st.json(output_dict)

        # Bước 4: Lưu vào lịch sử (TRUYỀN THÊM BIẾN SCORE)
        database.save_to_db(user_input, label, score)

# 6. Hiển thị lịch sử
st.markdown("---")
st.subheader("📜 Lịch sử phân loại")

# Load dữ liệu từ database
history_df = database.load_history()

if not history_df.empty:
    # Hiển thị bảng full chiều rộng
    st.dataframe(history_df, use_container_width=True)
else:
    st.info("Chưa có dữ liệu lịch sử.")

# Footer
st.markdown("---")
st.caption("Đồ án môn học: Seminar Chuyên đề - 2025")