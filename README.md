# Digital Certificate Verification System

A professional, enterprise-grade digital certificate verification system built for educational institutions. This system enables secure issuance, verification, and management of digital certificates with cryptographic security, audit trails, and real-time verification capabilities.

## 🎯 Features

### Certificate Management
- **Digital Certificate Issuance**: Institutions can issue digital certificates with unique certificate numbers
- **Cryptographic Security**: SHA-256 hash generation for tamper detection
- **QR Code Generation**: Automatic QR code embedding for easy scanning and verification
- **Expiry Tracking**: Automatic expiry calculation and status tracking
- **Metadata Storage**: Store comprehensive information including grade, score, course details, and skills covered

### Verification Methods
- **Certificate Number Verification**: Instant verification using unique certificate numbers
- **Cryptographic Hash Verification**: Tamper-proof verification using SHA-256 hashes
- **QR Code Scanning**: Mobile-friendly QR code verification
- **Real-time Verification**: Immediate validation status with timestamps

### Recipient Management
- **Recipient Registration**: Add and manage certificate recipients
- **Verification Tokens**: One-time use verification tokens sent via email
- **Token Resend**: Resend verification tokens to recipients
- **Status Tracking**: Track verification status of each recipient

### Audit & Security
- **Verification Logs**: Complete audit trail of all certificate verifications
- **Verification Counting**: Track number of times each certificate is verified
- **Timestamp Recording**: Record exact time and date of verifications
- **IP Logging**: Log IP addresses for security auditing
- **Verification Methods**: Track which verification method was used

### Multi-Institution Support
- **Multiple Organizations**: Support for multiple certificate-issuing institutions
- **Institution Management**: Create, update, and manage institutions
- **Segregated Data**: Clear separation of certificates by institution
- **Institution Statistics**: Track certificates and verification counts per institution

## 🏗️ Architecture

### Backend Stack
- **FastAPI 0.104.1** - Modern asynchronous Python web framework
- **SQLAlchemy 2.0.23** - Powerful ORM for database management
- **SQLite** - Lightweight database for development and deployment
- **Pydantic 2.5.0** - Data validation using Python type annotations
- **Cryptography 41.0.7** - Cryptographic operations for hash generation
- **QRCode 7.4.2** - QR code generation library

### Frontend Stack
- **React 18.2.0** - Modern UI library with hooks
- **Vite 5.0.8** - Lightning-fast build tool
- **React Router DOM 6.20.0** - Client-side routing
- **Axios 1.6.2** - Promise-based HTTP client
- **Tailwind CSS 3.3.6** - Utility-first CSS framework

### Database Schema
```
Institution
├── name (str, unique)
├── email (str, unique)
├── phone_number (str)
├── registration_number (str, unique)
├── logo_url (str)
├── website (str)
├── location (str)
├── description (text)
├── is_active (bool)
└── Certificates (relationship)

Certificate
├── certificate_number (str, unique)
├── title (str)
├── institution_id (FK)
├── issue_date (date)
├── expiry_date (date, nullable)
├── is_expired (bool, computed)
├── verification_hash (str, unique) - SHA-256
├── qr_code_image (bytes)
├── grade (str)
├── score (str)
├── course_name (str)
├── course_code (str)
├── duration (str)
├── skills_covered (str)
├── description (text)
├── is_active (bool)
├── verification_count (int)
└── Relationships
    ├── Recipients (one-to-many)
    └── VerificationLogs (one-to-many)

Recipient
├── first_name (str)
├── last_name (str)
├── email (str)
├── certificate_id (FK)
├── registration_number (str)
├── roll_number (str)
├── department (str)
├── batch_year (int)
├── date_of_birth (date, nullable)
├── phone_number (str, nullable)
├── verification_token (str, unique)
├── token_expires_at (datetime)
├── is_verified (bool)
└── verified_at (datetime, nullable)

VerificationLog
├── certificate_id (FK)
├── verification_method (str) [by-certificate-number, by-hash, by-qr-code]
├── is_valid (bool)
├── verification_ip (str)
├── verified_at (datetime, auto)
└── additional_details (json, nullable)
```

### API Endpoints

#### Institutions (7 endpoints)
- `POST /institutions` - Create institution
- `GET /institutions` - List institutions
- `GET /institutions/{id}` - Get institution details
- `PUT /institutions/{id}` - Update institution
- `DELETE /institutions/{id}` - Delete institution
- `GET /institutions/{id}/statistics` - Get institution statistics

#### Certificates (14 endpoints)
- `POST /certificates` - Issue new certificate
- `GET /certificates` - List certificates
- `GET /certificates/{id}` - Get certificate details
- `PUT /certificates/{id}` - Update certificate
- `DELETE /certificates/{id}` - Delete certificate
- `POST /certificates/verify/by-certificate-number` - Verify by number
- `POST /certificates/verify/by-hash` - Verify by hash
- `GET /certificates/{id}/verification-logs` - Get verification logs
- `GET /certificates/{id}/statistics` - Get certificate statistics

#### Recipients (9 endpoints)
- `POST /recipients` - Register recipient
- `GET /recipients` - List recipients
- `GET /recipients/certificate/{cert_id}` - List recipients by certificate
- `GET /recipients/{id}` - Get recipient details
- `PUT /recipients/{id}` - Update recipient
- `DELETE /recipients/{id}` - Delete recipient
- `POST /recipients/{id}/verify` - Verify recipient with token
- `POST /recipients/{id}/resend-token` - Resend verification token

## 🚀 Key Features Explained

### Cryptographic Security
Each certificate is assigned a unique SHA-256 hash that serves as a cryptographic fingerprint. This hash cannot be forged and ensures certificate authenticity.

### Verification Methods
Three verification approaches ensure accessibility:
1. **Certificate Number** - Simple alphanumeric code
2. **Hash-based** - Cryptographic verification for highest security
3. **QR Code** - Mobile-friendly scanning

### Audit Trail
Every verification attempt is logged with:
- Certificate ID being verified
- Verification method used
- Verification result (valid/invalid)
- Client IP address
- Exact timestamp

### Email Integration
Recipients receive verification tokens via email which must be used within 24 hours for one-time verification.

## 📊 Data Seeding

The system includes a comprehensive data seeding script that generates:
- **3 realistic institutions** with varying sizes and niches
- **45+ authentic certificates** across multiple course types
- **100+ recipients** with realistic personal information
- **150+ verification logs** demonstrating usage patterns

This enables complete end-to-end testing without extensive manual data entry.

## 🔐 Security Considerations

- All certificates have cryptographic SHA-256 hashes
- Verification tokens expire after 24 hours
- One-time use verification tokens
- IP logging for all verifications
- Tamper-proof QR codes with embedded data
- No sensitive data in URLs
- CORS headers properly configured
- Input validation on all endpoints

## 📱 Responsive Design

The frontend is fully responsive and works seamlessly on:
- Desktop browsers (1920px+)
- Tablets (768px - 1024px)
- Mobile devices (320px - 767px)

## 🎓 College-Oriented Features

- Integration with academic institutions
- Support for course codes, departments, and batch years
- Academic grading system (Grade and Score/Percentage)
- Batch year tracking for cohort management
- Skills and competencies coverage
- Registration and Roll number support

## 📄 License

This project is developed for educational purposes.

## 👥 Support

For issues or feature requests, please contact the development team.
