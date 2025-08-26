1. Setup Instructions

# Setup

1. Clone the repository:
   bash
   git clone <repo_url>
   cd <repo_folder>

2. Create and activate virtual environment:

python -m venv venv
source venv/bin/activate   # Linux/macOS
venv\Scripts\activate      # Windows


3. Install dependencies:

pip install -r requirements.txt


4. Run the FastAPI server:

uvicorn app.main:app --reload



---

### **2. Example Requests with `curl` + Python Client**

markdown
# Example Requests

## POST /in.php (queue task)
curl -X POST http://localhost:8000/in.php \
  -F "method=base64" \
  -F "body=<base64_string>" \
  -F "key=API_KEY"

curl -X POST http://localhost:8000/in.php \
  -F "method=post" \
  -F "file=@<file>" \
  -F "key=API_KEY"

## GET /res.php (check task or balance)
curl "http://localhost:8000/res.php?key=API_KEY&id=123456789"
curl "http://localhost:8000/res.php?key=API_KEY&action=getbalance"

## POST /solve.php (sync solve)
curl -X POST http://localhost:8000/solve.php \
  -F "method=base64" \
  -F "body=<base64_string>" \
  -F "key=API_KEY"

curl -X POST http://localhost:8000/solve.php \
  -F "method=post" \
  -F "file=@<file>" \
  -F "key=API_KEY"


---

3. How to Solve with solve.php

# Instant (Sync) Solve

1. Use POST /solve.php with file or base64 image.
2. Receive response instantly:

OK|<captcha_text>




---

4. How to Solve with in.php

# Queue Task (Async)

1. Use POST /in.php with file or base64 image.
2. Receive task_id:

OK|<task_id>

3. Poll /res.php?id=<task_id> until result is ready:

CAPCHA_NOT_READY OK|<captcha_text> ERROR_CAPTCHA_UNSOLVABLE




---

5. How to Check Balance

# Balance Check

GET /res.php?action=getbalance&key=API_KEY  

Response:

10.50  # USD balance




---

6. Error Codes Table

Code	Description

ERROR_WRONG_USER_KEY	API key is invalid
ERROR_ZERO_BALANCE	No funds left
ERROR_BAD_INPUT_DATA	Missing or incorrect parameters
ERROR_CAPTCHA_UNSOLVABLE	CAPTCHA could not be solved
CAPCHA_NOT_READY	CAPTCHA still being solved
ERROR_SERVER_ERROR	Internal server error


