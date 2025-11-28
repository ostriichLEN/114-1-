# 環境
FROM python:3.9-slim

# 安裝pyfiglet
RUN pip install pyfiglet

# 工作目錄
WORKDIR /app

# 複製程式
COPY app.py .

# 啟動服務
CMD ["python", "app.py"]