# 📖 Session Management in Express.js

---

## 📌 Overview

This implementation demonstrates session management using Express.js and `express-session`.

The application creates a session during login, stores a username in the session, accesses the session data on a profile page, and destroys the session during logout.

---

## 🎯 Objective

To understand:

- Express Sessions
- Creating session variables
- Accessing session data
- Session expiration
- Destroying sessions
- Basic login/profile/logout flow

---

## 💻 Technologies Used

- Node.js
- Express.js
- JavaScript
- express-session

---

## 🔐 Session Configuration

The application uses the `express-session` middleware to manage user sessions.

**Session configuration:**

```javascript
app.use(
    session({
        secret: 'mySecretKey',
        resave: false,
        saveUninitialized: false,
        cookie: {
            maxAge: 60000
        }
    })
);
```

The session cookie has a lifetime of:

```text
60000 milliseconds = 1 minute
```

---

## ✨ Features Implemented

### 1. 🔑 Login — Create Session

**Route:**

```text
GET /login
```

The username is stored in the session:

```javascript
req.session.username = 'JohnDoe';
```

**Response:**

```text
Session started for JohnDoe
```

### 2. 👤 Profile — Access Session

**Route:**

```text
GET /profile
```

The application checks:

```javascript
if (req.session.username)
```

**If the session exists:**

```text
Welcome JohnDoe
```

**Otherwise:**

```text
Please log in first.
```

### 3. 🚪 Logout — Destroy Session

**Route:**

```text
GET /logout
```

The session is destroyed using:

```javascript
req.session.destroy()
```

**After successful destruction:**

```text
Session destroyed successfully
```

---

## 🔄 Application Flow

The application follows this session management flow:

```text
       /login
          |
          v
    Create Session
          |
          v
    Store Username
          |
          v
       /profile
          |
          v
    Read Session Data
          |
          v
       /logout
          |
          v
    Destroy Session
```

---

## 🛣️ Application Routes

The application implements the following routes:

| Method | Route | Purpose |
|---|---|---|
| GET | `/login` | Create session |
| GET | `/profile` | Access session data |
| GET | `/logout` | Destroy session |

---

## 📂 Project Structure

```text
Day_4(Session)/
│
├── app.js
├── package.json
└── README.md
```

---

## 🚀 How to Run

### Step 1: Install Dependencies

Open the project folder in VS Code and run:

```bash
npm install
```

### Step 2: Run the Application

Execute:

```bash
node app.js
```

### Step 3: Test the Application

Open the following URLs in your browser in the given order:

**1. Login**

```text
http://localhost:3000/login
```

Creates a session and stores the username.

**2. Profile**

```text
http://localhost:3000/profile
```

Displays the username stored in the session.

**3. Logout**

```text
http://localhost:3000/logout
```

Destroys the existing session.

**4. Access Profile Again**

```text
http://localhost:3000/profile
```

After logout, the profile page should display:

```text
Please log in first.
```

---

## 📚 Concepts Demonstrated

This implementation provides practical understanding of:

- Express.js
- express-session
- Session middleware
- `req.session`
- Session variables
- Session cookies
- Cookie expiration
- `maxAge`
- `req.session.destroy()`
- Creating sessions
- Accessing session data
- Destroying sessions
- Basic session-based authentication flow

---

## 🧭 Navigation

⬅️ Back to Unit 1

📖 Back to Theory

🏠 Back to Main Repository

---

## 👩‍💻 Submitted By

**Hrishitha Badavath**

- **SAP ID:** 590015596
- **Course:** Backend Development
- **University:** UPES

---

**Session Management in Express.js:** Demonstration of creating, accessing, expiring, and destroying sessions using Express.js.