# 🏋️ Energym – Fitness Club Management System
### PHP → Django Conversion | Python + Django + MySQL

---

## 📁 Project Structure

```
energym/
├── manage.py
├── requirements.txt
├── README.md
│
├── energym/                    # Django project config
│   ├── __init__.py
│   ├── settings.py             ← replaces head.php (DB config, session)
│   ├── urls.py                 ← main URL router
│   └── wsgi.py
│
├── gym/                        # Main application
│   ├── __init__.py
│   ├── apps.py
│   ├── models.py               ← all tbl* MySQL tables → Django ORM models
│   ├── views.py                ← all PHP page logic → Python view functions
│   ├── urls.py                 ← URL patterns for every PHP page
│   ├── forms.py                ← replaces raw PHP $_POST form handling
│   ├── admin.py                ← replaces PHP admin panel
│   └── migrations/
│       ├── __init__.py
│       └── 0001_initial.py     ← database migration (CREATE TABLE)
│
└── gym/templates/gym/          # Django templates (HTML)
    ├── base.html               ← header.php + menu.php + footer.php
    ├── index.html              ← index.php
    ├── register.html           ← register.php
    ├── login.html              ← login.php
    ├── welcome.html            ← welcome.php  (products listing)
    ├── viewdetails.html        ← viewdetails.php
    ├── viewcart.html           ← viewcart.php
    ├── address.html            ← address.php
    ├── addaddress.html         ← addaddress.php
    ├── bill.html               ← bill.php
    ├── thankyou.html           ← thankyou.php
    ├── orders.html             ← orders.php
    ├── bmi.html                ← bmi.php
    └── feedback.html           ← feedback.php
```

---

## 🗺️ PHP → Django Module Mapping

| PHP File | Django Equivalent | Notes |
|---|---|---|
| `head.php` | `settings.py` | DB config, session |
| `header.php` | `base.html` (top section) | |
| `menu.php` | `base.html` (nav section) | Dynamic auth menu |
| `footer.php` | `base.html` (footer) | |
| `index.php` | `views.home` → `index.html` | Hero carousel |
| `register.php` | `views.register` → `register.html` | |
| `questions.php` | Merged into `register` | Combined into one view |
| `login.php` | `views.user_login` → `login.html` | |
| `logout.php` | `views.user_logout` | `session_destroy()` → `logout()` |
| `welcome.php` | `views.welcome` → `welcome.html` | Search + category filter |
| `viewdetails.php` | `views.view_details` → `viewdetails.html` | Add to cart |
| `viewcart.php` | `views.view_cart` → `viewcart.html` | |
| `delete.php` | `views.delete_cart_item` | GET id → proper DELETE view |
| `address.php` | `views.address_list` → `address.html` | |
| `addaddress.php` | `views.add_address` → `addaddress.html` | |
| `bill.php` | `views.bill` → `bill.html` | |
| `thankyou.php` | `views.thank_you` → `thankyou.html` | |
| `orders.php` | `views.orders` → `orders.html` | |
| `bmi.php` | `views.bmi` → `bmi.html` | |
| `feedback.php` | `views.feedback` → `feedback.html` | |

---

## 🗄️ Database Schema (MySQL)

```sql
-- tbluser → auth_user + gym_userprofile
CREATE TABLE gym_userprofile (
  id        INT PRIMARY KEY AUTO_INCREMENT,
  user_id   INT UNIQUE REFERENCES auth_user(id),
  gender    VARCHAR(10),
  phone     VARCHAR(15),
  pfitness  VARCHAR(30),
  typefood  VARCHAR(10),
  rate      VARCHAR(20),
  height    FLOAT,
  weight    FLOAT,
  food      TEXT
);

-- tblcategory → gym_category
CREATE TABLE gym_category (
  id   INT PRIMARY KEY AUTO_INCREMENT,
  name VARCHAR(100)
);

-- tblpackage → gym_package
CREATE TABLE gym_package (
  id             INT PRIMARY KEY AUTO_INCREMENT,
  category_id    INT REFERENCES gym_category(id),
  name           VARCHAR(200),
  price          DECIMAL(10,2),
  discount_price DECIMAL(10,2),
  description    TEXT,
  video          VARCHAR(500),
  image          VARCHAR(255),
  months         INT DEFAULT 1
);

-- tblcart → gym_cartitem
CREATE TABLE gym_cartitem (
  id         INT PRIMARY KEY AUTO_INCREMENT,
  user_id    INT REFERENCES auth_user(id),
  package_id INT REFERENCES gym_package(id),
  quantity   INT DEFAULT 1,
  date_added DATE,
  time_added TIME,
  status     VARCHAR(20) DEFAULT 'Order Placed',
  paid       BOOLEAN DEFAULT FALSE
);

-- tbladdress → gym_address
CREATE TABLE gym_address (
  id      INT PRIMARY KEY AUTO_INCREMENT,
  user_id INT REFERENCES auth_user(id),
  address TEXT
);

-- tblfeedback → gym_feedback
CREATE TABLE gym_feedback (
  id         INT PRIMARY KEY AUTO_INCREMENT,
  user_id    INT REFERENCES auth_user(id),
  feedback   TEXT,
  created_at DATETIME
);
```

---

## ⚙️ Installation & Setup

### Prerequisites
- Python 3.10+
- pip
- MySQL (optional – SQLite works out of the box for development)

### Step 1 – Clone / Extract the project
```bash
cd energym
```

### Step 2 – Create and activate a virtual environment
```bash
python -m venv venv

# Windows
venv\Scripts\activate

# macOS / Linux
source venv/bin/activate
```

### Step 3 – Install dependencies
```bash
pip install -r requirements.txt
```

### Step 4 – Configure the database

**SQLite (default – zero config, great for development):**
Nothing to change. The project uses SQLite by default.

**MySQL (production):**
1. Create a database: `CREATE DATABASE dbgym CHARACTER SET utf8mb4;`
2. Edit `energym/settings.py` – uncomment the MySQL block and fill in credentials.
3. Install MySQL client: `pip install mysqlclient`

### Step 5 – Run migrations
```bash
python manage.py migrate
```

### Step 6 – Create a superuser (Admin panel access)
```bash
python manage.py createsuperuser
```

### Step 7 – Run the development server
```bash
python manage.py runserver
```

### Step 8 – Open in browser
| URL | Page |
|---|---|
| http://127.0.0.1:8000/ | Home |
| http://127.0.0.1:8000/register/ | Register |
| http://127.0.0.1:8000/login/ | Login |
| http://127.0.0.1:8000/welcome/ | Products (login required) |
| http://127.0.0.1:8000/admin/ | Django Admin Panel |

---

## 🔐 Admin Panel
Visit `http://127.0.0.1:8000/admin/` and log in with the superuser credentials.

From the admin you can:
- Add / edit **Categories** and **Packages**
- Manage **Users** and their profiles
- View **Cart Items** and **Orders**
- Read **Feedback**
- Assign **Diet Recommendations** to user profiles

---

## 🔒 Security Improvements over PHP version

| PHP Issue | Django Fix |
|---|---|
| Raw SQL (`mysqli_query`) with `$_POST` → SQL Injection | Django ORM with parameterised queries |
| Plain-text passwords stored in `upass` | `create_user()` → bcrypt hashed passwords |
| No CSRF protection on forms | `{% csrf_token %}` on every form |
| `extract($_POST)` – mass assignment risk | Typed `Form` classes with explicit fields |
| No login required checks | `@login_required` decorator on every protected view |
| SQL injection in search: `like '%$txtsearch%'` | ORM: `filter(name__icontains=search)` |

---

## 📦 requirements.txt
```
Django==4.2.7
mysqlclient==2.2.0        # only needed for MySQL; remove for SQLite
Pillow==10.1.0
django-crispy-forms==2.1
crispy-bootstrap4==2023.1
```
