# Address Book API

## Setup Instructions

### 1. Clone repository
```
git clone <your-repo-url>
cd address-book-api
```

### 2. Create virtual environment
```
python -m venv venv
source venv/bin/activate   # Linux/Mac
venv\Scripts\activate     # Windows
```

### 3. Install dependencies
```
pip install -r requirements.txt
```

### 4. Run application
```
uvicorn app.main:app --reload
```

### 5. Open Swagger Docs
http://127.0.0.1:8000/docs
