# 📖 Theory — Unit 1, Day 4: Session Management in Express.js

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

The application checks whether the session username exists:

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

### Step 1: Open