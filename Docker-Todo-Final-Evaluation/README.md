# 🐳 Dockerized To-Do Application

A simple and responsive **To-Do Application built using Django and Docker**, demonstrating CRUD operations, containerization, and persistent database storage.

---

## 📌 1. Project Overview

This project demonstrates how to containerize a Django web application using Docker.

Users can manage their daily tasks through a simple interface. Docker ensures that the application runs in an isolated environment, while volume mapping keeps database information safe even when containers are removed and recreated.

## 🎯 2. Project Objectives

- 📝 Create and manage daily tasks
- 👀 View all available tasks
- ✏️ Update existing tasks
- 🗑️ Delete tasks
- ✅ Mark tasks as completed or incomplete
- 🐳 Run the Django application inside a Docker container
- 💾 Maintain database persistence using Docker volumes

## 🛠️ 3. Technologies Used

| Technology | Purpose |
|---|---|
| 🐍 Python 3.12 | Programming language |
| 🎸 Django 6.1.3 | Backend web framework |
| 🗄️ SQLite | Database |
| 🐳 Docker | Application containerization |
| 🌐 HTML & CSS | Frontend design |

## 📂 4. Project Structure

```text
Docker-Todo-Final-Evaluation/
│
├── 📁 todo/
├── 📁 todo_project/
├── 📁 templates/
│   └── 📁 todo/
│       ├── home.html
│       └── update.html
│
├── 📁 docker-data/
│   └── db.sqlite3
│
├── 📁 screenshots/
│
├── 🐳 Dockerfile
├── 🚫 .dockerignore
├── 📄 requirements.txt
├── 📄 manage.py
└── 📘 README.md
```

## 🐳 5. Docker Configuration

The application is containerized using a custom Dockerfile.

The Docker configuration:

- Uses `python:3.12-slim` as the base image.
- Installs dependencies from `requirements.txt`.
- Copies the Django application into the container.
- Exposes port `8000`.
- Runs the Django development server on `0.0.0.0:8000`.

## 🏗️ 6. Build the Docker Image

Run the following command from the project directory:

```bash
docker build -t todo-app:v1 .
```

This builds the Docker image with the name `todo-app` and tag `v1`.

## 🚀 7. Run the Docker Container

```bash
docker run -d --name todo-container -p 8080:8000 -v "$(pwd)/docker-data:/app/docker-data" todo-app:v1
```

**Command explanation:**

- `-d` – Runs the container in detached mode.
- `--name` – Assigns the name `todo-container`.
- `-p 8080:8000` – Maps host port 8080 to container port 8000.
- `-v` – Mounts the local database directory into the container.
- `todo-app:v1` – Specifies the Docker image.

## 🌐 8. Access the Application

Once the container is running, open the application in your browser:

🔗 **http://localhost:8080**

**Port Mapping:**

| Host | Container |
|---|---|
| 8080 | 8000 |

## 💾 9. Docker Volume & Data Persistence

A Docker bind mount is used to preserve database information.

**Volume mapping:**

```bash
-v "$(pwd)/docker-data:/app/docker-data"
```

**Database location:**

```text
docker-data/db.sqlite3
```

The local `docker-data` directory is connected to `/app/docker-data` inside the container.

✨ This ensures that the SQLite database remains available even after stopping and removing the Docker container.

## ⌨️ 10. Docker Commands Used

**🔍 View Docker images**

```bash
docker images
```

**📦 View running containers**

```bash
docker ps
```

**📋 View all containers**

```bash
docker ps -a
```

**📜 View container logs**

```bash
docker logs todo-container
```

**🖥️ Access the running container**

```bash
docker exec -it todo-container bash
```

**🗄️ Check database storage inside the container**

```bash
docker exec todo-container ls -lh /app/docker-data/
```

**⏹️ Stop the container**

```bash
docker stop todo-container
```

**🗑️ Remove the container**

```bash
docker rm todo-container
```

## 🧪 11. Data Persistence Verification

The persistence functionality was tested using the following steps:

1. 🟢 Built the Docker image and started the container.
2. 📝 Created tasks using the To-Do application.
3. 💾 Verified that the SQLite database was stored in the local `docker-data` directory.
4. ⏹️ Stopped the running Docker container.
5. 🗑️ Removed the old container.
6. 🔄 Created a new container using the same Docker image and volume mapping.
7. 🌐 Opened the application again at `http://localhost:8080`.
8. ✅ Verified that previously created tasks were still visible.

**🎉 Result:** All previously stored tasks remained available after container recreation. This confirms that Docker volume persistence is working successfully.

## 📸 12. Screenshots

The `screenshots/` folder contains evidence of the Docker implementation, including:

- 🏗️ Docker image build success
- 🟢 Running Docker container
- 🌐 Application running in the browser
- 💾 Database stored in the local directory
- ⏹️ Container stopped and removed
- 🔄 New container created
- ✅ Data persistence after container recreation

## 🏁 13. Conclusion

The Django To-Do Application was successfully containerized using Docker.

The project demonstrates CRUD functionality, Docker image creation, container management, port mapping, and persistent database storage using bind mounts.

**✨ The application continues to retain its data even after the original Docker container is removed and recreated.**

---

### 👩‍💻 Project: Dockerized To-Do Application