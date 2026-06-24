# NomadFi PyCharm Live Rates + Chatbot

Đây là bản code chạy trên PyCharm cho web NomadFi.

## Tính năng chính

- Flask backend.
- Cập nhật tỷ giá hiện tại qua API `open.er-api.com`.
- Bảng tỷ giá: USD/VND, EUR/VND, JPY/VND, KRW/VND, CNY/VND.
- Chatbot tư vấn demo về:
  - tỷ giá
  - đổi tiền
  - du học/du lịch
  - FX Simulator
  - gói Premium
  - mua sắm DDP
  - rủi ro pháp lý/bảo mật
- FX Simulator mô phỏng.
- Travel Planner.
- Culture Market DDP.

## Cách chạy trên PyCharm

1. Giải nén file ZIP.
2. Mở thư mục `nomadfi_pycharm_chatbot_live` bằng PyCharm.
3. Mở Terminal trong PyCharm.
4. Chạy lệnh:

```bash
pip install -r requirements.txt
python app.py
```

5. Mở trình duyệt:

```text
http://127.0.0.1:5000
```

## Lưu ý

- Máy cần có Internet để lấy tỷ giá hiện tại.
- Nếu API lỗi hoặc không có mạng, web tự chuyển sang dữ liệu mẫu để không bị crash.
- Chatbot trong bản này là chatbot rule-based, không cần API key ChatGPT.
- Nếu muốn dùng ChatGPT thật, cần tích hợp OpenAI API riêng.
