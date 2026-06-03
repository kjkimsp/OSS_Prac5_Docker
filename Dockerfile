# 1. 파이썬 3.9 환경을 사용합니다.
FROM python:3.9-slim

# 2. 컨테이너 내부의 작업 폴더를 /app으로 지정합니다.
WORKDIR /app

# 3. requirements.txt를 먼저 복사하고 라이브러리를 설치합니다.
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# 4. 나머지 모든 파일(main.py, json 등)을 컨테이너 안으로 복사합니다.
COPY . .

# 5. 내부 포트 8000번으로 FastAPI 앱을 실행합니다.
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]