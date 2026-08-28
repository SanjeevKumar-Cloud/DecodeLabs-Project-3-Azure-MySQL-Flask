# 🚀 DecodeLabs Project 3 — Azure MySQL Flask Application

> **Production-style cloud application deployed on Microsoft Azure**

A hands-on cloud deployment connecting an **Ubuntu 24.04 LTS Azure Virtual Machine** to **Azure Database for MySQL Flexible Server** through private Azure networking, with a Flask application served by Gunicorn and Nginx.

This project was completed as part of my **Cloud Computing internship journey with DecodeLabs**.

---

## 📌 Project Overview

The final application stack is:

**Internet → Nginx → Gunicorn → Flask → Private Azure VNet → Azure Database for MySQL**

The application retrieves live records from the MySQL database and renders them dynamically in a web dashboard.

---

## 🏗️ Architecture

```text
                         INTERNET
                            │
                         HTTP :80
                            │
                            ▼
                   ┌─────────────────┐
                   │      Nginx      │
                   │ Reverse Proxy   │
                   └────────┬────────┘
                            │
                      127.0.0.1:5000
                            │
                            ▼
                   ┌─────────────────┐
                   │    Gunicorn     │
                   │   WSGI Server   │
                   └────────┬────────┘
                            │
                            ▼
                   ┌─────────────────┐
                   │   Flask App     │
                   │ Python Web App  │
                   └────────┬────────┘
                            │
                       Private VNet
                            │
                        TCP :3306
                            │
                            ▼
             ┌─────────────────────────────┐
             │ Azure Database for MySQL   │
             │ Flexible Server            │
             │                             │
             │ decodelabs_project3         │
             │ └── interns                 │
             └─────────────────────────────┘
```

---

## ☁️ Azure Infrastructure

### Compute

- **Azure Virtual Machine**
- **Ubuntu 24.04 LTS**
- SSH-based Linux administration
- Flask application hosted on the VM

### Networking

- Azure Virtual Network
- Application VM subnet
- Private MySQL connectivity
- Private DNS resolution
- Network Security Group rules
- HTTP access through port **80**
- MySQL connectivity through private port **3306**
- Gunicorn kept private on `127.0.0.1:5000`

### Database

- **Azure Database for MySQL — Flexible Server**
- Private connectivity from the application VM
- Database: `decodelabs_project3`
- Table: `interns`

---

## 🗄️ Database Schema

| Column | Type | Description |
|---|---|---|
| `id` | INT | Auto-increment primary key |
| `name` | VARCHAR(100) | Intern name |
| `role` | VARCHAR(100) | Internship role |
| `cloud` | VARCHAR(50) | Cloud platform |
| `project` | VARCHAR(150) | Project name |

### Sample Project Data

| ID | Name | Role | Cloud | Project |
|---:|---|---|---|---|
| 1 | Sanjeev Kumar | Cloud Engineer Intern | Microsoft Azure | DecodeLabs Project 3 |
| 2 | Alex Sharma | Cloud Computing Intern | Microsoft Azure | Azure MySQL Integration |
| 3 | Rahul Verma | DevOps Intern | Microsoft Azure | Virtual Network & Database |

---

## 🐍 Application Layer

The application was developed using **Python and Flask**.

It:

1. Loads database configuration from environment variables.
2. Connects to Azure Database for MySQL.
3. Queries the `interns` table.
4. Retrieves database records.
5. Renders the results dynamically using a Jinja2 HTML template.

---

## 🔐 Security

Database credentials are not stored directly in the source code.

Environment variables are loaded using `python-dotenv`.

Sensitive configuration is stored locally in:

```text
.env
```

The `.env` file is excluded from Git using `.gitignore`.

The Python virtual environment and generated Python cache files are also excluded from version control.

```gitignore
.env
venv/
__pycache__/
*.pyc
```

> **Never commit passwords, API keys, access tokens, or other secrets to source control.**

---

## ⚙️ Production-Style Application Stack

### Gunicorn

Gunicorn is used as the WSGI server for the Flask application.

The application is bound internally to:

```text
127.0.0.1:5000
```

Port 5000 is not exposed publicly.

### Nginx

Nginx acts as the public reverse proxy:

```text
Client
  ↓
HTTP :80
  ↓
Nginx
  ↓
Gunicorn :5000
  ↓
Flask
```

### systemd

Gunicorn is managed through:

```text
decodelabs-app.service
```

This provides:

- Automatic startup
- Service management
- Automatic restart
- Independence from the SSH session

---

## 🧪 Verification

Multiple layers of the deployment were tested successfully.

### Private MySQL Connectivity

The Azure VM successfully resolved the private MySQL endpoint and established a TCP connection on port `3306`.

### Database Verification

```text
Database created
      ↓
Table created
      ↓
Records inserted
      ↓
Records queried
```

### Flask Verification

The application successfully returned:

```text
HTTP Status: 200
```

and rendered database records dynamically.

### Gunicorn Verification

Gunicorn successfully served the Flask application through:

```text
127.0.0.1:5000
```

### Nginx Verification

Nginx successfully proxied HTTP traffic from:

```text
HTTP :80
```

to the internal Gunicorn application.

### systemd Verification

The application service was verified as:

```text
active (running)
```

The service was restarted successfully and continued serving the application.

### Public Application

The final dashboard was successfully accessed through the Azure VM public IP.

---

## 📁 Project Structure

```text
DecodeLabs-Project-3-Azure-MySQL-Flask/
│
├── README.md
├── app.py
├── requirements.txt
├── .gitignore
│
├── templates/
│   └── index.html
│
└── screenshots/
    ├── 01-...
    ├── 02-...
    ├── 03-...
    └── ...
```

> Deployment screenshots are maintained separately in the `screenshots/` directory.

---

## 📦 Python Dependencies

Dependencies are recorded in:

```text
requirements.txt
```

Main components include:

```text
Flask
mysql-connector-python
python-dotenv
gunicorn
```

Install them with:

```bash
pip install -r requirements.txt
```

---

## 🚀 Application Setup

Create and activate a virtual environment:

```bash
python3 -m venv venv
source venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Configure the required environment variables:

```text
MYSQL_HOST
MYSQL_USER
MYSQL_PASSWORD
MYSQL_DATABASE
```

Run the application for development testing:

```bash
python app.py
```

For the deployed configuration, Gunicorn runs behind Nginx and is managed by systemd.

---

## 🔄 Deployment Flow

```text
1. Create Azure Virtual Network
          ↓
2. Configure private networking
          ↓
3. Deploy Azure MySQL Flexible Server
          ↓
4. Deploy Ubuntu Azure VM
          ↓
5. Configure SSH access
          ↓
6. Verify private MySQL connectivity
          ↓
7. Create database and table
          ↓
8. Insert and verify records
          ↓
9. Build Flask application
          ↓
10. Secure credentials with environment variables
          ↓
11. Configure Gunicorn
          ↓
12. Configure Nginx
          ↓
13. Configure systemd
          ↓
14. Verify application and service restart
          ↓
15. Push project to GitHub
```

---

## 🛠️ Technology Stack

| Category | Technology |
|---|---|
| Cloud | Microsoft Azure |
| Compute | Azure Virtual Machine |
| OS | Ubuntu 24.04 LTS |
| Networking | Azure Virtual Network |
| Database | Azure Database for MySQL Flexible Server |
| Web Framework | Flask |
| WSGI Server | Gunicorn |
| Web Server | Nginx |
| Service Manager | systemd |
| Database Driver | MySQL Connector/Python |
| Configuration | python-dotenv |
| Version Control | Git |
| Repository | GitHub |

---

## 🎯 Key Learning Outcomes

This project provided practical experience with:

- Azure Virtual Machines
- Azure Virtual Networks
- Private cloud networking
- Azure Database for MySQL
- Linux server administration
- SSH
- MySQL
- Python Flask
- Gunicorn
- Nginx reverse proxy
- systemd services
- Environment-based configuration
- Git and GitHub
- Cloud application deployment
- Application/database troubleshooting

---

## 📸 Deployment Evidence

Screenshots documenting the implementation will be maintained in the `screenshots/` directory.

The evidence set covers:

- Azure infrastructure
- Private networking
- MySQL deployment and connectivity
- Database and table creation
- Application integration
- Gunicorn
- Nginx
- systemd
- Public web application

---

## 🔗 Repository

**GitHub:**  
https://github.com/SanjeevKumar-Cloud/DecodeLabs-Project-3-Azure-MySQL-Flask

---

## 🙏 Acknowledgement

This project was completed as part of my **Cloud Computing internship journey with DecodeLabs**.

The project provided hands-on experience in connecting cloud infrastructure, Linux services, networking, application components, and a managed database into a working cloud application.

---

## 🚀 Project Status

**Completed ✅**

The application is deployed on Microsoft Azure and successfully connects a Flask application running on an Ubuntu VM to a private Azure MySQL database through Azure networking, with Nginx, Gunicorn, and systemd providing the application-serving layer.
