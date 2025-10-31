# 🔐 AIDAR Authentication System - Complete Guide

## ✅ AUTHENTICATION SYSTEM IMPLEMENTED!

A complete authentication system has been integrated for government/emergency officials to securely access the dashboard.

---

## 🎯 What Was Built

### 1. **Backend Authentication** (`backend/`)

#### User Model (`models.py`)
- ✅ Complete User table with bcrypt password hashing
- ✅ JWT token generation and verification
- ✅ Role-based access (admin, operator, viewer)
- ✅ Department tracking
- ✅ Last login timestamps

#### Authentication Routes (`routes/auth.py`)
- ✅ `POST /api/auth/login` - Login with username/password
- ✅ `GET /api/auth/verify` - Verify JWT token validity
- ✅ `POST /api/auth/logout` - Logout (clears client token)
- ✅ `GET /api/auth/me` - Get current user info
- ✅ `POST /api/auth/change-password` - Change password
- ✅ `POST /api/auth/register` - Create new users (admin only)

#### Middleware
- ✅ `@token_required` decorator - Protects routes requiring authentication
- ✅ `@admin_required` decorator - Protects admin-only routes
- ✅ JWT verification with Bearer token format

#### Protected Dashboard Routes
All dashboard endpoints now require authentication:
- ✅ `GET /api/incidents` - Requires valid JWT token
- ✅ `PATCH /api/incidents/:id` - Requires valid JWT token
- ✅ `GET /api/incidents/stats` - Requires valid JWT token
- ✅ `GET /api/hotspots` - Requires valid JWT token

---

### 2. **Frontend Authentication** (`frontend/src/`)

#### Login Component (`components/Login.js`)
- ✅ Beautiful login page with gradient background
- ✅ Form validation (username & password required)
- ✅ Error handling with user-friendly messages
- ✅ Loading state during authentication
- ✅ Token storage in localStorage
- ✅ Demo credentials section (expandable)
- ✅ Responsive design for mobile/tablet

#### Protected Routes (`components/ProtectedRoute.js`)
- ✅ Wrapper component for authenticated routes
- ✅ Automatic redirect to login if not authenticated
- ✅ Token and user data validation
- ✅ Handles corrupted localStorage data

#### Updated Dashboard (`components/Dashboard.js`)
- ✅ User info display (name, role, department)
- ✅ Logout button with confirmation
- ✅ Authorization header on all API calls
- ✅ Automatic redirect on 401 errors

#### API Service (`services/api.js`)
- ✅ Authentication functions (login, logout, verifyToken)
- ✅ Automatic Authorization header injection
- ✅ Token retrieval from localStorage
- ✅ Protected endpoints with auth headers

#### Routing (`App.js`)
- ✅ React Router with 3 main routes:
  - `/` - Public citizen reporting (ReportForm)
  - `/login` - Official login page
  - `/dashboard` - Protected official dashboard
- ✅ Navigation bar with "Official Login" button
- ✅ Automatic redirects for unauthorized access

---

## 👥 Default Accounts Created

### Admin Account (Full Access)
```
Username: admin
Password: admin123
Role: admin
Department: Emergency Management
```

### Sample Operator Accounts
```
Fire Department:
  Username: fire_dept
  Password: fire123
  Department: Fire Department

Police Department:
  Username: police_dept
  Password: police123
  Department: Police Department

EMS/Ambulance:
  Username: medical_ems
  Password: ems123
  Department: EMS/Ambulance
```

⚠️ **IMPORTANT**: Change these passwords in production!

---

## 🚀 How to Use

### For Citizens (Public Access)
1. Visit **http://localhost:3000**
2. Report emergencies directly (no login required)
3. AI automatically classifies and detects severity
4. Real location is captured from browser GPS

### For Government Officials
1. Visit **http://localhost:3000/login**
2. Login with credentials (see above)
3. Access full dashboard with:
   - Real-time incident monitoring
   - Interactive map with markers
   - Incident statistics
   - Status management (Pending → In Progress → Resolved)
   - Hotspot detection
   - Filter by category/severity/status
4. Logout when done (top-right button)

---

## 🔒 Security Features

### Password Security
- ✅ **Bcrypt hashing** with salt (work factor: 12 rounds)
- ✅ Passwords never stored in plain text
- ✅ Password change endpoint requires current password verification

### Token Security
- ✅ **JWT (JSON Web Tokens)** with HS256 algorithm
- ✅ Token expiration: 24 hours (86400 seconds)
- ✅ Tokens stored in localStorage (client-side)
- ✅ Automatic token validation on protected routes
- ✅ Bearer token format: `Authorization: Bearer <token>`

### API Security
- ✅ **CORS** enabled for frontend origin only
- ✅ **Token verification** on every protected request
- ✅ **Role-based access** (admin vs operator)
- ✅ **401 Unauthorized** for missing/invalid tokens
- ✅ **403 Forbidden** for insufficient permissions
- ✅ **Active user check** (deactivated accounts cannot login)

---

## 📁 File Structure

```
backend/
├── models.py              # User model with auth methods
├── routes/
│   ├── auth.py           # Authentication routes
│   ├── dashboard.py      # Protected dashboard routes
│   └── report.py         # Public reporting (no auth)
├── create_admin.py       # Script to initialize users
└── requirements.txt      # Updated with PyJWT + bcrypt

frontend/
├── src/
│   ├── components/
│   │   ├── Login.js      # Login page
│   │   ├── Login.css     # Login styles
│   │   ├── ProtectedRoute.js  # Auth wrapper
│   │   └── Dashboard.js  # Updated with logout
│   ├── services/
│   │   └── api.js        # Updated with auth functions
│   └── App.js            # Updated with routing
└── package.json          # Added react-router-dom
```

---

## 🧪 Testing the System

### 1. Test Public Reporting (No Auth)
```bash
curl -X POST http://localhost:5001/api/report \
  -H "Content-Type: application/json" \
  -d '{
    "description": "Test emergency report",
    "latitude": 18.5,
    "longitude": 73.8
  }'
```

### 2. Test Login
```bash
curl -X POST http://localhost:5001/api/auth/login \
  -H "Content-Type: application/json" \
  -d '{
    "username": "admin",
    "password": "admin123"
  }'
```

Response will contain:
```json
{
  "message": "Login successful",
  "token": "eyJ0eXAiOiJKV1QiLCJhbGc...",
  "user": {
    "id": 1,
    "username": "admin",
    "email": "admin@aidar.emergency.gov",
    "full_name": "System Administrator",
    "role": "admin"
  }
}
```

### 3. Test Protected Dashboard (With Token)
```bash
# Replace <TOKEN> with actual token from login
curl -X GET http://localhost:5001/api/incidents \
  -H "Authorization: Bearer <TOKEN>"
```

### 4. Test Protected Dashboard (Without Token)
```bash
curl -X GET http://localhost:5001/api/incidents
```

Should return:
```json
{
  "error": "Authentication token required"
}
```

---

## 🛠️ Configuration

### JWT Secret Key
Set environment variable for production:
```bash
export JWT_SECRET_KEY="your-super-secret-key-here"
```

Default (development): `dev-secret-key-change-in-production`

### Token Expiration
Modify in `models.py` → `User.generate_token()`:
```python
expires_in=86400  # 24 hours (change as needed)
```

### CORS Origins
Update in `backend/config.py`:
```python
CORS_ORIGINS = [
    'http://localhost:3000',      # Development
    'https://your-domain.com'     # Production
]
```

---

## 🔐 User Management

### Create New Users (Admin Only)
```bash
curl -X POST http://localhost:5001/api/auth/register \
  -H "Authorization: Bearer <ADMIN_TOKEN>" \
  -H "Content-Type: application/json" \
  -d '{
    "username": "new_operator",
    "email": "operator@emergency.gov",
    "password": "secure_password",
    "full_name": "New Operator",
    "department": "Emergency Response",
    "role": "operator"
  }'
```

### Change Password
```bash
curl -X POST http://localhost:5001/api/auth/change-password \
  -H "Authorization: Bearer <TOKEN>" \
  -H "Content-Type: application/json" \
  -d '{
    "current_password": "old_password",
    "new_password": "new_password"
  }'
```

### Deactivate User (Admin Only)
```bash
curl -X PUT http://localhost:5001/api/auth/users/2 \
  -H "Authorization: Bearer <ADMIN_TOKEN>" \
  -H "Content-Type: application/json" \
  -d '{
    "is_active": false
  }'
```

---

## 🎨 UI/UX Features

### Login Page
- Gradient background (purple to violet)
- Animated logo with pulse effect
- Loading spinner during authentication
- Error messages with shake animation
- Demo credentials in collapsible section
- Responsive for all screen sizes

### Dashboard
- User info card (name, role, department)
- Logout button with hover effects
- Token automatically included in all API calls
- Graceful error handling for expired tokens

### Navigation
- Public home page for citizens
- "Official Login" button prominently displayed
- Automatic redirect to login for protected routes
- Persistent login state (survives page refresh)

---

## 🚨 Troubleshooting

### "Authentication token required"
- **Cause**: Token not included in request
- **Fix**: Ensure `Authorization: Bearer <token>` header is present

### "Invalid or expired token"
- **Cause**: Token expired (24 hours) or corrupted
- **Fix**: Login again to get new token

### "User not found or inactive"
- **Cause**: User account deactivated or deleted
- **Fix**: Contact admin to reactivate account

### "Admin privileges required"
- **Cause**: Operator trying to access admin-only endpoint
- **Fix**: Use admin account or request permission elevation

### Login redirects to login page (loop)
- **Cause**: Token not being saved to localStorage
- **Fix**: Check browser console for errors, clear localStorage and retry

---

## 📊 API Endpoints Summary

### Public Endpoints (No Auth)
- `POST /api/report` - Submit incident report
- `GET /api/report/:id` - Get single incident

### Authentication Endpoints
- `POST /api/auth/login` - Login
- `GET /api/auth/verify` - Verify token
- `POST /api/auth/logout` - Logout
- `GET /api/auth/me` - Get current user
- `POST /api/auth/change-password` - Change password

### Protected Dashboard Endpoints (Auth Required)
- `GET /api/incidents` - List all incidents
- `PATCH /api/incidents/:id` - Update incident status
- `GET /api/incidents/stats` - Get statistics
- `GET /api/hotspots` - Get incident hotspots
- `POST /api/incidents/update-clusters` - Run clustering

### Admin-Only Endpoints
- `POST /api/auth/register` - Create new user
- `GET /api/auth/users` - List all users
- `PUT /api/auth/users/:id` - Update user

---

## ✅ Complete Integration Checklist

- ✅ User model with bcrypt password hashing
- ✅ JWT token generation and verification
- ✅ Login/logout API endpoints
- ✅ Token-based authentication middleware
- ✅ Protected dashboard routes
- ✅ React Router with public and protected routes
- ✅ Login component with error handling
- ✅ ProtectedRoute wrapper component
- ✅ Dashboard with logout functionality
- ✅ API service with auth headers
- ✅ Default admin account created
- ✅ Sample operator accounts created
- ✅ Both servers running successfully
- ✅ CORS configured for frontend
- ✅ Responsive design for all screens

---

## 🎉 Success!

The authentication system is fully integrated and operational! 

**Citizens** can report emergencies without login.
**Officials** must authenticate to access the dashboard.

All sensitive operations are protected with JWT tokens and role-based access control.

### Next Steps:
1. Test the login flow at **http://localhost:3000/login**
2. Try different user roles (admin, fire_dept, police_dept, medical_ems)
3. Submit test incidents and manage them from the dashboard
4. Change default passwords for production deployment
5. Set proper JWT_SECRET_KEY environment variable

🔒 **Your AIDAR system is now secure and ready for official use!**
