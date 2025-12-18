# Flask Enterprise Boilerplate

A production-ready, modular, and secure Flask boilerplate designed for rapid development of scalable web applications. This template comes pre-configured with authentication, database connection, modular Jinja2 templating, and a professional Bootstrap admin dashboard structure.

**Version:** 1.0.0
**License:** MIT

---

## 🚀 Key Features

* **Modular Architecture:** Clean separation of concerns with modular templates (`sidebar`, `topbar`, `footer`, `base`).
* **Secure Authentication:** Built-in Login/Logout system using `Werkzeug` password hashing (PBKDF2/SHA256).
* **Environment Management:** Uses `.env` for secure configuration (Database credentials, Secret Keys) via `python-dotenv`.
* **MySQL Integration:** Ready-to-use MySQL connector with robust error handling.
* **Responsive UI:** Integrated Bootstrap Admin Dashboard with optimized asset loading.
* **Jinja2 Templating:** Includes dynamic active states for sidebar menus and master layout inheritance.

---

## 🛠️ Tech Stack

* **Backend:** Python 3.x, Flask
* **Database:** MySQL / MariaDB
* **Frontend:** HTML5, CSS3, Bootstrap 4/5, jQuery
* **Templating Engine:** Jinja2

---

## ⚙️ Installation Guide

Follow these steps to set up the project locally.

### 1. Clone the Repository
If you are using this as a template, click **"Use this template"** on GitHub. Otherwise:
```bash
git clone [https://github.com/YOUR_USERNAME/YOUR_REPO_NAME.git](https://github.com/YOUR_USERNAME/YOUR_REPO_NAME.git)
cd YOUR_REPO_NAME
