# 🧪 Experiment 12 — Node.js, Express.js & EJS

---

## 📌 Experiment Overview

This experiment demonstrates the fundamentals of backend web development using **Node.js and Express.js**.

The application implements multiple Express routes, different response formats, route parameters, query parameters, POST requests, request body handling, HTTP status codes, and server-side rendering using EJS.

## 🎯 Objective

The objective of this experiment is to understand and implement:

- Node.js server-side development
- Express.js server creation
- GET and POST routes
- Plain text, HTML, and JSON responses
- HTTP status codes
- Route parameters and query parameters
- Request body handling
- Basic login and registration endpoints
- EJS template engine
- Server-Side Rendering (SSR)
- Passing backend data to frontend templates

## 💻 Technologies Used

- Node.js
- Express.js
- EJS
- HTML5
- CSS3
- JavaScript
- REST-style HTTP routes

---

## ⚙️ Express Server

The Express application is created using:

```javascript
const express = require('express');
const app = express();

const PORT = 3000;
```

The server runs at:

```text
http://localhost:3000
```

## 🛣️ Express Routes

The application contains several routes demonstrating different backend concepts.

### 1. Home Route

**Endpoint:** `GET /`

**Response:**

```text
Welcome to Express!
```

This demonstrates a basic Express route using `res.send()`.

### 2. Plain Text Response

**Endpoint:** `GET /text`

**Response:**

```text
This is plain text response
```

This demonstrates sending a simple text response from an Express server.

### 3. HTML Response

**Endpoint:** `GET /html`

The server directly returns HTML content:

```html
<h1>HTML Response</h1>
<p>This is HTML content</p>
```

This demonstrates sending HTML directly from an Express route.

### 4. JSON Response

**Endpoint:** `GET /json`

**Response:**

```json
{
  "message": "This is JSON response",
  "status": "success",
  "data": {
    "name": "Student",
    "course": "Backend Development"
  }
}
```

This demonstrates sending JSON data using:

```javascript
res.json()
```

## 📡 HTTP Status Codes

The `/status` endpoint demonstrates how Express can return a custom HTTP status code.

**Endpoint:** `GET /status`

**Response:**

Status: `201 Created`

```json
{
  "message": "Created successfully"
}
```

Implemented using:

```javascript
res.status(201).json({
    message: "Created successfully"
});
```

## 🔗 Route Parameters

Express route parameters are used to capture values directly from the URL.

### User Route

**Example:**

```text
/user/5
```

**Route:**

```javascript
app.get('/user/:id', ...)
```

The value can be accessed using:

```javascript
req.params.id
```

**Example response:**

```json
{
  "message": "User details",
  "userId": "5"
}
```

### Product Route

The application also demonstrates multiple route parameters.

**Example:**

```text
/product/electronics/101
```

**Route:**

```text
/product/:category/:id
```

**Example response:**

```json
{
  "category": "electronics",
  "productId": "101"
}
```

## 🔍 Query Parameters

The application demonstrates retrieving query parameters using:

```javascript
req.query
```

### Search Endpoint

**Example:**

```text
/search?q=node&page=2&limit=5
```

The server reads the query parameters using:

```javascript
const { q, page, limit } = req.query;
```

If `page` and `limit` are not supplied, the application uses:

```javascript
page = 1;
limit = 10;
```

This demonstrates how query parameters can be used to handle search information and pagination.

## 🧮 Calculator Endpoint

A calculator is implemented using query parameters.

**Endpoint:** `/calculate`

**Example:**

```text
/calculate?num1=10&num2=5&operation=add
```

**Supported operations:**

