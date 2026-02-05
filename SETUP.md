# Setup Guide - Digital Certificate Verification System

## Prerequisites

- Python 3.8+ installed
- Node.js 16+ and npm installed
- Git (optional)
- A code editor (VS Code recommended)

## Backend Setup

### 1. Navigate to Backend Directory

```bash
cd DigitalCertificateVerificationSystem/backend
```

### 2. Create Virtual Environment

**Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**macOS/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Seed Database with Test Data

```bash
python seed_data.py
```

This will create:
- SQLite database (`app.db`)
- 3 institutions
- 45+ certificates
- 100+ recipients
- 150+ verification logs

Output:
```
Database seeded successfully!
Summary:
- Institutions: 3
- Certificates: 45
- Recipients: 105
- Verification Logs: 158
```

### 5. Start Backend Server

```bash
python run.py
```

The server will start at `http://localhost:8000`

**Available endpoints:**
- API Documentation: http://localhost:8000/docs (Swagger UI)
- Alternative Documentation: http://localhost:8000/redoc (ReDoc)
- Health Check: http://localhost:8000/health

## Frontend Setup

### 1. Navigate to Frontend Directory

```bash
cd DigitalCertificateVerificationSystem/frontend
```

### 2. Install Dependencies

```bash
npm install
```

### 3. Start Development Server

```bash
npm run dev
```

The frontend will start at `http://localhost:5173`

### 4. Build for Production

```bash
npm run build
```

## Full-Stack Running

### Option 1: Two Terminal Windows

**Terminal 1 - Backend:**
```bash
cd DigitalCertificateVerificationSystem/backend
source venv/bin/activate  # or venv\Scripts\activate on Windows
python run.py
```

**Terminal 2 - Frontend:**
```bash
cd DigitalCertificateVerificationSystem/frontend
npm run dev
```

### Option 2: Sequential (Development)

First run database setup:
```bash
cd backend
python seed_data.py
```

Then in one terminal, start the backend:
```bash
python run.py
```

In another terminal, start the frontend:
```bash
cd ../frontend
npm run dev
```

## Environment Configuration

### Backend Configuration

The backend is configured to:
- Run on port **8000**
- Use SQLite database at `./app.db`
- Accept CORS requests from:
  - `http://localhost:5173` (Vite dev server)
  - `http://localhost:3000`
  - `http://localhost:8080`

To change these settings, edit `backend/main.py`.

### Frontend Configuration

The frontend is configured to:
- Run on port **5173**
- Connect to backend at `http://localhost:8000`

To change these settings, edit `frontend/src/api/client.js`.

## Database

The system uses SQLite, which stores data in `backend/app.db`.

### Reset Database

To start fresh with a clean database:

1. Delete `backend/app.db`
2. Run `python seed_data.py` to recreate and seed

## Testing

### Test Backend API

Use the Swagger UI at `http://localhost:8000/docs`:

1. Navigate to `http://localhost:8000/docs`
2. Expand any endpoint
3. Click "Try it out"
4. Fill in parameters
5. Click "Execute"

### Sample Requests

#### Verify a Certificate (by number)
```bash
curl -X POST "http://localhost:8000/certificates/verify/by-certificate-number" \
  -H "Content-Type: application/json" \
  -d '{"certificate_number": "CERT-001"}'
```

#### List All Institutions
```bash
curl "http://localhost:8000/institutions"
```

#### Create New Certificate
```bash
curl -X POST "http://localhost:8000/certificates" \
  -H "Content-Type: application/json" \
  -d '{
    "certificate_number": "NEW-001",
    "title": "BTech Computer Science",
    "institution_id": 1,
    "issue_date": "2024-01-15",
    "expiry_date": "2028-01-15",
    "course_name": "Bachelor of Technology",
    "course_code": "CS-001"
  }'
```

### Test Frontend UI

1. Navigate to `http://localhost:5173`
2. Test each page:

**Dashboard:**
- View statistics
- See institution count
- Review system features

**Verify Certificate:**
- Switch between verification methods
- Try certificate number verification
- Try hash-based verification

**Institutions:**
- Create new institution
- View all institutions
- Delete institutions

**Certificates:**
- Issue new certificates
- View all certificates
- Filter by status
- Delete certificates

**Recipients:**
- Add new recipients
- View recipients
- Filter by certificate
- Resend verification tokens

## Troubleshooting

### Backend Issues

#### Port 8000 Already in Use
```bash
# Change port in backend/main.py
# Or kill process using port 8000

# Windows:
netstat -ano | findstr :8000
taskkill /PID <PID> /F

# macOS/Linux:
lsof -i :8000
kill -9 <PID>
```

#### Module Not Found Errors
```bash
# Ensure virtual environment is activated and dependencies are installed
pip install -r requirements.txt
```

#### Database Errors
```bash
# Delete and recreate database
rm app.db
python seed_data.py
```

### Frontend Issues

#### Port 5173 Already in Use
```bash
# Vite will prompt to use next available port
# Or modify frontend/vite.config.js
```

#### Module Not Found Errors
```bash
# Reinstall dependencies
rm -rf node_modules package-lock.json
npm install
```

#### API Connection Errors
1. Verify backend is running on `http://localhost:8000`
2. Check CORS configuration in `backend/main.py`
3. Verify API base URL in `frontend/src/api/client.js`

### Common Issues

#### "Cannot find module" in backend
```bash
# Activate virtual environment first
source venv/bin/activate  # macOS/Linux
venv\Scripts\activate     # Windows
```

#### Frontend shows "Failed to fetch"
1. Check if backend server is running
2. Check network tab in browser dev tools
3. Verify URL in `frontend/src/api/client.js`

#### Verification always returns invalid
1. Ensure database is seeded with `python seed_data.py`
2. Check certificate number matches exactly
3. Review verification logs at `/certificates/{id}/verification-logs`

## Development Tips

### Database Inspection

View database queries by enabling SQLAlchemy logging in `backend/main.py`:

```python
import logging
logging.basicConfig()
logging.getLogger('sqlalchemy.engine').setLevel(logging.INFO)
```

### API Documentation

- Swagger UI: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`

### Frontend Development

Hot reload is enabled by default in Vite. Changes to source files will be reflected instantly in the browser.

### Commit Frequently

If using Git, commit your work frequently:
```bash
git add .
git commit -m "Description of changes"
```

## Next Steps

1. **Explore the Dashboard**: Understand the system architecture
2. **Verify Certificates**: Try different verification methods
3. **Create Test Data**: Add institutions, certificates, through UI
4. **Review API Documentation**: Visit `/docs` endpoint
5. **Customize**: Modify colors, add fields as needed

## Production Deployment

For production deployment:

1. **Backend:**
   - Use proper database (PostgreSQL recommended)
   - Set environment variables for secrets
   - Use a production ASGI server (Gunicorn, Uvicorn)
   - Configure proper CORS headers
   - Enable HTTPS

2. **Frontend:**
   - Run `npm run build`
   - Serve static files with a web server
   - Enable gzip compression
   - Configure caching headers

## Support

For issues or questions, refer to:
- [README.md](README.md) - Project overview
- [ARCHITECTURE.md](ARCHITECTURE.md) - System design
- [API_REFERENCE.md](API_REFERENCE.md) - Complete API documentation
