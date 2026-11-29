# TikTok AI Agent

## Chạy ứng dụng
```bash
pip install -r requirements.txt
streamlit run Main.py
```

## Thiết lập API Key trên Streamlit Community Cloud
Trong App settings → Secrets, thêm:

```toml
OPENAI_API_KEY = "YOUR_OPENAI_API_KEY"
```

Không commit API Key vào GitHub.

## Deploy
- Repository: chọn repo GitHub chứa `Main.py` và `requirements.txt`.
- Main file path: `Main.py`.
- Deploy, sau đó thêm `OPENAI_API_KEY` trong Secrets.
