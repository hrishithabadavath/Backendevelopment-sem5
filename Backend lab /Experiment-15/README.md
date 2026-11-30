# 📝 Experiment 15 — Django Todo Application

A database-driven Todo List web application developed using Django and SQLite as part of the Backend Development Lab.

The application demonstrates the development of a complete Django web application by allowing users to create, view, update, complete, and delete tasks while storing them persistently in a database.

---

## 📌 Experiment

**Experiment 15:** Web Application Development using Django

### Technology Stack

Python · Django · SQLite · HTML5 · CSS3 · JavaScript

---

## 🎯 Objective

The objective of this experiment is to understand how a complete database-backed web application can be developed using the Django framework.

The experiment focuses on:

- Creating a Django project
- Creating and configuring a Django application
- Understanding Django's project structure
- Defining database models
- Using Django ORM
- Creating and applying migrations
- Implementing views
- Configuring URL routing
- Processing user input
- Rendering HTML templates
- Implementing CRUD operations
- Managing tasks through Django Admin
- Using template inheritance and template includes
- Integrating CSS, JavaScript, and image assets
- Creating a responsive user interface
- Using SQLite for persistent storage

---

## 💡 Project Overview

The Django Todo Application is a task-management system where users can maintain and manage their daily tasks.

The application allows a user to:

- ➕ Add a new task
- 📋 View existing tasks
- ✅ Mark a task as completed
- 🔄 Change the completion status of a task
- 🗑️ Delete a task
- 💾 Store tasks persistently in SQLite
- ⚙️ Manage tasks through Django Admin

Unlike an in-memory Todo application, tasks remain available even after restarting the server because they are stored in the database.

---

## 🏗️ Django Architecture

The project follows Django's structured approach to web application development.

```text
                  USER
                    │
                    ▼
                  Browser
                    │
               HTTP Request
                    │
                    ▼
              ┌────────────┐
              │  urls.py   │
              │ URL Router │
              └─────┬──────┘
                    │
                    ▼
              ┌────────────┐
              │  views.py  │
              │ Application│
              │   Logic    │
              └─────┬──────┘
                    │
           ┌────────┴─────────┐
           ▼                  ▼
      models.py            Template
           │                  │
           ▼                  ▼
      Django ORM          HTML Page
           │                  │
           ▼                  │
        SQLite                │
           │                  │
           └────────┬─────────┘
                    ▼
               HTTP Response
                    │
                    ▼
                  Browser
```

---

## 📦 Django Project & Application

The project is organized into a Django project and a separate Django application.

```text
Experiment-15/
│
├── manage.py
├── db.sqlite3
├── README.md
│
├── todo_project/
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
│
├── todo/
│   ├── migrations/
│   ├── templates/
│   │   └── todo/
│   │       ├── base.html
│   │       ├── header.html
│   │       ├── footer.html
│   │       ├── task_list.html
│   │       └── add_task.html
│   │
│   ├── static/
│   │   └── todo/
│   │       ├── css/
│   │       │   └── style.css
│   │       ├── js/
│   │       │   └── app.js
│   │       └── images/
│   │           └── logo.svg
│   │
│   ├── admin.py
│   ├── apps.py
│   ├── models.py
│   ├── views.py
│   └── urls.py
│
└── screenshots/
    ├── home-page.png
    ├── add-task-page.png
    └── admin-tasks.png
```

### todo_project

Contains the configuration for the overall Django project, including settings and project-level URL routing.

### todo

Contains the actual Todo application functionality, including:

- Models
- Views
- URLs
- Templates
- Static files
- Admin configuration
- Application configuration

---

## 🗃️ Task Model

The application uses a Django model to represent Todo tasks.

Each task contains information such as:

```text
Task
│
├── title
├── completed
└── created_at
```

The model is defined as:

```python
from django.db import models


class Task(models.Model):
    title = models.CharField(max_length=200)
    completed = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title
```

Django converts the model definition into a corresponding database table.

---

## 🔄 Django ORM

The application uses the Django Object-Relational Mapper (ORM) to communicate with SQLite.

Instead of manually writing SQL queries, Django allows database operations through Python objects.

For example:

```python
Task.objects.all()
```

Creating a new task:

```python
Task.objects.create(title="Complete assignment")
```

Updating a task:

```python
task.completed = True
task.save()
```

Deleting a task:

```python
task.delete()
```

The ORM acts as an abstraction layer:

```text
Python Code
     │
     ▼
Django Model
     │
     ▼
Django ORM
     │
     ▼
SQL Query
     │
     ▼
SQLite Database
```

---

## ➕ Adding a Task

Users can enter a task through the Add Task interface.

The submitted form is processed by a Django view, which creates a new Task object and stores it in SQLite.

```text
Enter Task
    │
    ▼
Submit Form
    │
    ▼
Django View
    │
    ▼
Create Task Object
    │
    ▼
Django ORM
    │
    ▼
SQLite Database
    │
    ▼
Redirect to Todo List
```

The application also validates the submitted title to prevent empty tasks from being created.

---

## 📋 Displaying Tasks

Stored tasks are retrieved from the database through the Django ORM.

```text
SQLite
   │
   ▼
Django ORM
   │
   ▼
Task Objects
   │
   ▼
Django View
   │
   ▼
HTML Template
   │
   ▼
Todo List
```

The view passes the retrieved tasks to the template so that they can be dynamically displayed on the homepage.

---

## ✅ Task Completion

The application allows users to change the completion status of a task.

A task can move between:

```text
Incomplete
    │
    ▼
 Completed
```

The corresponding value stored in the database is updated through the Django ORM.

For example:

```python
task.completed = not task.completed
task.save(update_fields=['completed'])
```

This demonstrates how existing database records can be modified through a Django application.

---

## 🗑️ Deleting Tasks

Tasks that are no longer required can be removed from the application.

```text
Select Task
     │
     ▼
Delete Request
     │
     ▼
Django View
     │
     ▼
Find Task
     │
     ▼
Delete Through ORM
     │
     ▼
SQLite Updated
     │
     ▼
Redirect to Task List
```

The delete operation is performed using a POST request and includes CSRF protection.

---

## 🔁 CRUD Operations

The application demonstrates the major database operations required by a backend application.

| Operation | Implementation |
|---|---|
| Create | Add a new Todo task |
| Read | Display stored tasks |
| Update | Change task completion status |
| Delete | Remove a task |

```text
              TODO APPLICATION
                   │
         ┌─────────┼──────────┐
         │         │          │
         ▼         ▼          ▼
       Create     Read      Update
         │         │          │
         └─────────┼──────────┘
                   │
                   ▼
                 Delete
                   │
                   ▼
                Django ORM
                   │
                   ▼
                  SQLite
```

---

## 🛣️ URL Routing

Django uses URL configuration to map browser requests to the appropriate view.

The application uses the following routes:

| URL | Purpose |
|---|---|
| `/` | Display all tasks |
| `/add/` | Add a new task |
| `/toggle/<task_id>/` | Change task completion status |
| `/delete/<task_id>/` | Delete a task |

The basic flow is:

```text
Browser Request
      │
      ▼
Project urls.py
      │
      ▼
Application urls.py
      │
      ▼
Matching View
      │
      ▼
Response
```

This keeps routing separate from application logic and makes the project easier to organize.

---

## 👁️ Django Views

Views contain the application's request-processing logic.

The application implements views for:

- Displaying all tasks
- Adding new tasks
- Changing task completion status
- Deleting tasks

A view can:

- Receive an HTTP request
- Retrieve data from the database
- Process submitted form data
- Create database records
- Update existing records
- Delete records
- Render a template
- Redirect the user

Views connect the URL layer, database layer, and presentation layer.

---

## ⚙️ Django Admin

Django Admin provides an interface to manage application data through the browser.

The Task model is registered in `admin.py` using Django's admin interface.

The configuration includes:

- Displaying task title, completion status, and creation date
- Filtering tasks based on completion status
- Searching tasks by title
- Editing completion status directly in the task list

The admin configuration uses:

```python
from django.contrib import admin
from .models import Task


@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):
    list_display = ('title', 'completed', 'created_at')
    list_filter = ('completed',)
    search_fields = ('title',)
    list_editable = ('completed',)
```

The Django Admin interface makes it easier to manage database records without manually accessing SQLite.

---

## 🎨 Django Templates

The Todo interface is generated using Django templates.

Templates allow dynamic data to be inserted into HTML pages.

The application uses:

- `base.html` – Common page layout
- `header.html` – Navigation and application branding
- `footer.html` – Footer section
- `task_list.html` – Displays the task list
- `add_task.html` – Provides the task creation form

### Template Inheritance

The application uses `{% extends %}` to reuse the common layout defined in `base.html`.

For example:

```django
{% extends 'todo/base.html' %}
```

This avoids repeating the same HTML structure across multiple pages.

### Template Includes

The application uses `{% include %}` to insert reusable components such as the header and footer.

For example:

```django
{% include 'todo/header.html' %}
{% include 'todo/footer.html' %}
```

This keeps the templates organized and makes the application easier to maintain.

---

## 🎨 CSS, JavaScript & Static Files

The application uses Django static files to manage its styling, scripts, and image assets.

### CSS

The `style.css` file is used to:

- Style the Todo interface
- Improve the visual appearance of buttons and forms
- Organize the task list
- Provide responsive layouts
- Improve the overall user experience

### JavaScript

The `app.js` file adds client-side functionality, including:

- Automatically focusing the task input field
- Displaying a confirmation before deleting a task
- Logging a message when the JavaScript file loads successfully

### Image Asset

The application includes a custom SVG logo located inside the static images directory.

```text
todo/static/todo/
│
├── css/
│   └── style.css
│
├── js/
│   └── app.js
│
└── images/
    └── logo.svg
```

---

## 📱 Responsive Design

The application uses responsive CSS to support different screen sizes.

The interface was tested using mobile device emulation.

Responsive design helps ensure that:

- The navigation adjusts to smaller screens
- Task cards remain readable
- Buttons and forms fit within the screen
- The application avoids horizontal overflow
- The Add Task page remains usable on mobile devices

---

## 💾 SQLite Database

The application uses SQLite as its database.

```text
db.sqlite3
```

SQLite is suitable for small Django applications and development because it:

- Requires no separate database server
- Stores the database in a single file
- Integrates directly with Django
- Supports relational database operations
- Provides persistent storage for application data

---

## 🔄 Database Migrations

Django migrations are used to synchronize Python model definitions with the database schema.

After creating or modifying models:

```bash
python manage.py makemigrations
```

This generates migration files.

The migrations are applied using:

```bash
python manage.py migrate
```

### Migration Flow

```text
models.py
    │
    ▼
makemigrations
    │
    ▼
Migration File
    │
    ▼
migrate
    │
    ▼
SQLite Database
```

---

## 📁 Project Structure

```text
Experiment-15/
│
├── manage.py
├── db.sqlite3
├── README.md
│
├── todo_project/
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
│
├── todo/
│   ├── migrations/
│   ├── templates/
│   │   └── todo/
│   │       ├── base.html
│   │       ├── header.html
│   │       ├── footer.html
│   │       ├── task_list.html
│   │       └── add_task.html
│   │
│   ├── static/
│   │   └── todo/
│   │       ├── css/style.css
│   │       ├── js/app.js
│   │       └── images/logo.svg
│   │
│   ├── admin.py
│   ├── apps.py
│   ├── models.py
│   ├── views.py
│   └── urls.py
│
├── screenshots/
│   ├── home-page.png
│   ├── add-task-page.png
│   └── admin-tasks.png
│
└── README.md
```

---

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend programming language |
| Django | Backend web framework |
| Django ORM | Database interaction |
| SQLite | Persistent relational database |
| HTML5 | Webpage structure |
| Django Templates | Dynamic server-side HTML rendering |
| CSS3 | Interface styling and responsive design |
| JavaScript | Client-side interactions |
| SVG | Application logo |
| VS Code | Development environment |

---

## 🚀 Installation & Setup

### Prerequisites

Make sure Python is installed:

```bash
python3 --version
```

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/hrishithabadavath/Backendevelopment-sem5.git
```

Navigate to the Experiment 15 directory:

```bash
cd Backendevelopment-sem5/"Backend lab "/Experiment-15
```

### 2️⃣ Create and Activate a Virtual Environment

```bash
python3 -m venv .venv
```

Activate the virtual environment:

```bash
source .venv/bin/activate
```

### 3️⃣ Install Django

```bash
pip install django
```

Check the installation:

```bash
django-admin --version
```

### 4️⃣ Apply Database Migrations

Run:

```bash
python manage.py makemigrations
python manage.py migrate
```

This prepares the SQLite database according to the Django models.

### 5️⃣ Start the Django Development Server

```bash
python manage.py runserver
```

You should see output similar to:

```text
Starting development server at http://127.0.0.1:8000/
```

### 6️⃣ Open the Application

Open your browser and visit:

```text
http://127.0.0.1:8000/
```

The Todo application should now be available.

### 7️⃣ Access Django Admin

Visit:

```text
http://127.0.0.1:8000/admin/
```

Log in using the superuser credentials created for the project.

---

## 🔄 Complete Application Workflow

```text
                    Start Server
                        │
                        ▼
                   Open Todo App
                        │
                        ▼
                 Retrieve Tasks
                        │
                        ▼
                   Display List
                        │
           ┌────────────┼────────────┐
           │            │            │
           ▼            ▼            ▼
        Add Task    Toggle Task   Delete Task
           │            │            │
           ▼            ▼            ▼
        CREATE       UPDATE        DELETE
           │            │            │
           └────────────┼────────────┘
                        │
                        ▼
                    Django ORM
                        │
                        ▼
                      SQLite
                        │
                        ▼
                     Redirect
                        │
                        ▼
                 Updated Todo List
```

---

## 📸 Final Output

The final application provides a functional Todo interface where tasks can be added, viewed, marked as completed, and deleted. All task information is stored persistently using Django and SQLite.

### 1. Home Page

![Home Page](screenshots/home-page.png)

### 2. Add Task Page

![Add Task Page](screenshots/add-task-page.png)

### 3. Django Admin Task Management

![Django Admin](screenshots/admin-tasks.png)

---

## 🧠 Concepts Practiced

This experiment provides practical experience with:

- Python backend development
- Django framework
- Django projects and applications
- Model–View–Template architecture
- URL routing
- Views and models
- Django templates
- Template inheritance
- Template includes
- Django ORM
- SQLite database
- Database migrations
- CRUD operations
- Django Admin
- Form processing
- CSRF protection
- HTTP requests and responses
- Redirects
- Static files
- CSS and JavaScript integration
- Responsive web design
- Persistent storage
- Dynamic server-side rendering

---

## 🎓 Learning Outcomes

After completing this experiment, I was able to:

- Create and configure a Django project
- Create and configure a Django application
- Understand Django's project structure
- Define database models
- Use Django ORM for database operations
- Create and apply migrations
- Configure URL routes
- Implement views for application logic
- Render dynamic HTML using Django templates
- Use template inheritance and includes
- Process user-submitted data
- Implement CRUD operations
- Register and manage models using Django Admin
- Integrate CSS, JavaScript, and image assets
- Create a responsive web interface
- Store application data persistently using SQLite
- Understand how Django connects URLs, views, models, templates, and databases

---

## 📚 Course Information

**Course:** Backend Development Lab  
**Experiment:** 15  
**Project:** Django Todo Application  
**Framework:** Django  
**Database:** SQLite  
**Focus:** Database-Backed Web Application Development

---

## 👩‍💻 Author

Hrishitha Badavath
590015596

Backend Development Lab — Experiment 15