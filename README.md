# Campus Grievance Portal

A full-stack web application designed for colleges and universities to streamline student grievance redressal with passwordless OTP authentication, automatic anti-ragging identity protection, and an administrative management dashboard.

---

## Features

- **Dual-Role Access Control**
  - **Student Portal:** Passwordless login via 4-digit OTP (sent via Gmail SMTP for email addresses or generated with a WhatsApp URL / console log for mobile numbers).
  - **Admin Portal:** Credential-protected dashboard to monitor and manage all submitted grievances.
- **Smart Anti-Ragging Auto-Anonymity**
  - Automatically scans complaint descriptions in real time (`oninput`) and checks the selected category (`Ragging & Harassment`).
  - When sensitive keywords (such as `ragging`, `harassment`, `bully`, `threat`, `abuse`, `blackmail`, etc.) are detected, the student's email is masked as `CONFIDENTIAL / ANONYMOUS` and personal identifiers (name and roll number) are omitted from the submitted report.
- **Grievance Lifecycle Management**
  - Categorized submissions: *Ragging & Harassment*, *Hostel & Infrastructure*, *Academics & Exams*, *Mess & Canteen*, *Library*, and *Other*.
  - Admin actions to update status (`Pending` → `Follow-up` / `Resolved`) or delete grievances.
- **In-Memory H2 Database & H2 Console**
  - Zero-setup embedded relational database with Spring Data JPA / Hibernate.

---

## Tech Stack

| Layer | Technology |
| :--- | :--- |
| **Frontend** | HTML5, CSS3, Vanilla JavaScript (Fetch API) |
| **Backend** | Java 17, Spring Boot 3.2.0 (`spring-boot-starter-web`, `spring-boot-starter-data-jpa`, `spring-boot-starter-mail`) |
| **Database** | H2 In-Memory Database (`jdbc:h2:mem:testdb`) |
| **Build Tool** | Apache Maven |

---

## Project Structure

```text
college/
├── index.html                                  # Login page (Student OTP & Admin login)
├── student-dashboard.html                      # Grievance submission form + auto-anonymity logic
├── admin-dashboard.html                        # Admin dashboard to view, update, and delete grievances
├── script.js                                   # Login & OTP verification frontend logic
├── style.css                                   # Login page styling
├── presentation.html                           # Interactive HTML slide deck
├── Campus_Grievance_Portal_Presentation.pptx   # PowerPoint presentation
├── Campus Grievance Portal - Project Presentation.pdf
├── Synopsis.docx                               # Project synopsis document
├── create_presentation.py                      # Python script used to generate the PPTX
└── grievance-backend/                          # Spring Boot backend
    ├── pom.xml
    └── src/main/
        ├── java/com/college/grievance/
        │   ├── GrievanceApplication.java
        │   ├── controller/GrievanceController.java
        │   ├── model/Grievance.java
        │   └── repository/GrievanceRepository.java
        └── resources/application.properties
```

---

## Getting Started

### Prerequisites
- **Java 17** or higher
- **Apache Maven 3.9+**

### 1. Configure Email OTP (Optional)
Update `grievance-backend/src/main/resources/application.properties` with your Gmail SMTP credentials (use a Gmail App Password rather than your main account password):

```properties
spring.mail.host=smtp.gmail.com
spring.mail.port=587
spring.mail.username=your-email@gmail.com
spring.mail.password=your-gmail-app-password
spring.mail.properties.mail.smtp.auth=true
spring.mail.properties.mail.smtp.starttls.enable=true
```

> **Note:** For mobile numbers, the backend logs the generated 4-digit OTP in the server console and returns a `whatsappUrl` to open WhatsApp with the pre-filled OTP message.

### 2. Start the Backend Server (Live on Port `8080`)

**Option A — Run directly with Maven (from project root):**
```bash
mvn spring-boot:run -f grievance-backend/pom.xml
```

**Option B — Run inside `grievance-backend` folder:**
```bash
cd grievance-backend
mvn spring-boot:run
```

**Option C — Build & run as a standalone JAR:**
```bash
cd grievance-backend
mvn clean package -DskipTests
java -jar target/grievance-backend-0.0.1-SNAPSHOT.jar
```

Once started, the backend server is live at:
- **API Base URL:** `http://localhost:8080/api`
- **H2 Database Console:** `http://localhost:8080/h2-console` (JDBC URL: `jdbc:h2:mem:testdb`, Username: `sa`, Password: *(leave blank)*)

### 3. Start the Frontend Live Server

You can open `index.html` directly, or serve the frontend on a local live port:

**Using Python:**
```bash
python -m http.server 5500
```
Then open `http://localhost:5500/index.html` in your browser.

**Or using VS Code:**
Right-click `index.html` → **Open with Live Server**.

---

## Deploying Live Online (GitHub Pages + Cloud Backend)

Because this project has static HTML/JS frontend files and a Java Spring Boot backend:

1. **Frontend (GitHub Pages / Netlify / Vercel):**
   - Push this repository to GitHub and enable **Settings → Pages** (Branch: `main`, Folder: `/ (root)`).
   - Update the API base URL (`http://localhost:8080`) in `script.js`, `student-dashboard.html`, and `admin-dashboard.html` to your deployed backend URL.

2. **Backend (Render / Railway / Cloud VM):**
   - Root Directory: `grievance-backend`
   - Build Command:
     ```bash
     mvn clean package -DskipTests
     ```
   - Start Command:
     ```bash
     java -Dserver.port=$PORT -jar target/grievance-backend-0.0.1-SNAPSHOT.jar
     ```

#### Default Login Credentials
- **Admin:**
  - **Email:** `admin@campus.com`
  - **Password:** `admin123`
- **Student:**
  - Enter any Gmail address (for email OTP) or 10-digit mobile number, click **Login / Send OTP**, then enter the 4-digit OTP.

---

## REST API Endpoints

Base URL: `http://localhost:8080/api`

| Method | Endpoint | Description |
| :--- | :--- | :--- |
| `POST` | `/login` | Admin login authentication |
| `POST` | `/send-otp` | Generate and send/log 4-digit student OTP |
| `POST` | `/verify-otp` | Verify student OTP |
| `POST` | `/grievances` | Submit a new grievance |
| `GET` | `/grievances` | Fetch all grievances |
| `PUT` | `/grievances/{id}/status` | Update grievance status (`Follow-up`, `Resolved`) |
| `DELETE` | `/grievances/{id}` | Delete a grievance by ID |
