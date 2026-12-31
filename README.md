<div align="center">

# Vitrin | ویترین

**Modern Persian RTL Women's Fashion E-Commerce Platform**\
**فروشگاه اینترنتی مدرن پوشاک زنانه (راست‌به‌چپ فارسی)**

[English](#-english) • [فارسی](#-%D9%81%D8%A7%D8%B1%D8%B3%DB%8C)

</div>

---

## English

### Overview

**Vitrin (ویترین)** is a full-stack Persian (RTL) e-commerce platform built for a women's clothing store. It pairs a **Django 5.2 + Django REST Framework** backend with a **React 19 + Vite 6 + Tailwind CSS 4** storefront, backed by **PostgreSQL 16** and **Redis 7**, and packaged for production behind **Nginx**, **Gunicorn**, and **Docker Compose**.

> **Status note:** The previously used domain (`vitrinsbz.ir`) is currently inactive. The full source code is maintained here on GitHub for local execution, portfolio review, and redeployment.

### Key Features

* **Product Catalog** — Categories, products, color/size variants, gallery images, slug-based URLs, filtering, pagination, and customer comments with moderation (`is_published`).
* **Wishlist** — User wishlist management across products.
* **Shopping Cart & Coupons** — Server-side cart backed by Redis/PostgreSQL, item quantity updates, and coupon validation & discount calculation.
* **Orders** — Order creation with unique order codes, status tracking, order cancellation, and itemized history.
* **Authentication & User Profiles** — JWT authentication (Simple JWT with 30-min access / 7-day refresh, rotation, and blacklisting), session/CSRF support, user profiles, and multiple shipping addresses.
* **API Documentation** — OpenAPI schema & interactive docs powered by `drf-spectacular` (enabled in development mode).
* **RTL Persian Storefront** — Built with React 19, React Router 7, Tailwind CSS 4, and the `Vazirmatn` font.
* **DevOps & CI/CD** — Multi-stage Docker builds, Nginx reverse proxy with ACME challenge support, GitHub Actions CI (`black`, `isort`, `flake8`, migration check, `pytest` coverage, Docker dry-run), Commitlint on PRs, and GHCR + SSH deployment workflow.

### Tech Stack

| Layer | Technologies |
| :--- | :--- |
| **Backend** | Python 3.12 / 3.13, Django 5.2.19, Django REST Framework 3.17, Simple JWT, `drf-spectacular`, `django-filter`, `django-cors-headers`, `django-environ`, Gunicorn |
| **Database & Cache** | PostgreSQL 16, Redis 7 (`django-redis`) |
| **Frontend** | React 19, React Router 7, Vite 6, Tailwind CSS 4, Vazirmatn |
| **Infrastructure** | Docker, Docker Compose, Nginx, Certbot (Let's Encrypt) |
| **CI/CD & Quality** | GitHub Actions, GHCR, Black, isort, Flake8 (`flake8-django`), pytest (`pytest-django`, `pytest-cov`), Commitlint, Dependabot |

### Project Structure

```text
vitrin/
├── .github/
│   ├── dependabot.yml
│   └── workflows/
│       ├── ci.yml              # Lint, migration check, tests, Docker dry-run
│       ├── commitlint.yml      # Conventional commits check on PRs
│       └── deploy.yml          # Build & push images to GHCR + SSH deploy
├── backend/
│   ├── config/
│   │   ├── settings/           # base.py, development.py, staging.py, production.py
│   │   ├── asgi.py
│   │   ├── urls.py
│   │   └── wsgi.py
│   ├── users/                  # CustomUser, Profile, Address, JWT auth
│   ├── products/               # Category, Product, Variant, Image, Comment, Wishlist
│   ├── cart/                   # Cart, CartItem, Coupon & validation service
│   ├── orders/                 # Order, OrderItem & order creation service
│   ├── requirements/           # base, development, production, testing, lint
│   ├── Dockerfile
│   ├── Dockerfile.dev
│   ├── docker-entrypoint.sh
│   ├── manage.py
│   └── pyproject.toml          # black, isort, pytest, coverage config
├── frontend/                   # React 19 + Vite 6 + Tailwind CSS 4 storefront
├── nginx/
│   ├── Dockerfile              # Multi-stage frontend build + Nginx runtime
│   └── default.conf            # Reverse proxy, static/media serving, ACME
├── docker-compose.yml          # development & production profiles
├── .commitlintrc.json
└── README.md
```

### Quick Start (Local with Docker Compose)

1. **Clone the repository**

   ```bash
   git clone https://github.com/Rasoul0786/vitrin.git
   cd vitrin
   ```

2. **Create environment variables**

   ```bash
   cp backend/.env.example backend/.env
   # Edit backend/.env with your local database, Redis, and secret key values
   ```

3. **Start the development stack**

   ```bash
   docker compose --profile development up --build
   ```

   * Backend API: `http://localhost:8000/api/`
   * Frontend dev server: `http://localhost:5173/`
   * PostgreSQL: `localhost:5432`
   * Redis: `localhost:6379`

4. **Create a superuser (optional)**

   ```bash
   docker compose --profile development exec backend-dev python manage.py createsuperuser
   ```

### Local Development (Without Docker for Backend)

```bash
cd backend
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements/development.txt

python manage.py migrate
python manage.py runserver
```

### Quality Checks & Tests

```bash
cd backend
black --check .
isort --check-only .
flake8 .
python manage.py check
python manage.py makemigrations --check --dry-run
pytest --cov=users --cov=products --cov=cart --cov=orders --cov-report=term-missing
```

### API Endpoints Overview

All backend routes are mounted under `/api/`:

* **Auth & Users** — `/api/auth/csrf/`, `/api/auth/login/`, `/api/auth/signup/`, `/api/auth/refresh/`, `/api/auth/logout/`, `/api/me/`, `/api/addresses/`
* **Products & Wishlist** — `/api/categories/`, `/api/products/`, `/api/products/<slug>/comments/`, `/api/wishlist/`
* **Cart** — `/api/cart/` (including coupon endpoint)
* **Orders** — `/api/orders/` (list, create, detail, cancel)
* **OpenAPI / Swagger** — Available in `DEBUG=True` mode via `drf-spectacular`.

### CI/CD Workflows

* **`ci.yml`** runs on pushes and PRs to `main` and `develop`:
  1. `Lint & Format` (`black`, `isort`, `flake8`)
  2. `Check Migrations` (`manage.py check` + `makemigrations --check --dry-run`)
  3. `Tests` (`pytest` across Python 3.12 and 3.13 with coverage XML upload)
  4. `Docker Build (dry-run)` (PRs targeting `main`)
* **`commitlint.yml`** enforces Conventional Commits on PRs.
* **`deploy.yml`** builds and pushes `backend` and `frontend` images to GHCR (`ghcr.io/rasoul0786/vitrin/*`) and deploys via SSH (`DEPLOY_HOST`, `DEPLOY_USER`, `DEPLOY_KEY`, `DEPLOY_PATH`, `GHCR_READ_TOKEN`, `GHCR_USERNAME`).

### Known Limitations & Notes

* Online payment gateway integration is not yet implemented.
* Frontend calls for contact, newsletter, and password-change endpoints are not yet wired into Django `urls.py`.
* Order detail lookup uses DRF's default `pk` lookup on the backend while parts of the frontend reference `order_code`.
* Ensure TLS certificates (Certbot) and a port `443` server block are configured in `nginx/default.conf` before enabling `SECURE_SSL_REDIRECT=True` in production.
* No `LICENSE` file is currently included in the repository.

---

## فارسی

### معرفی پروژه

**ویترین (Vitrin)** یک فروشگاه اینترنتی فول‌استک و راست‌به‌چپ (RTL) فارسی برای فروش پوشاک زنانه است. این پروژه از بک‌اند **Django 5.2 + DRF** و فرانت‌اند **React 19 + Vite 6 + Tailwind CSS 4** به همراه پایگاه داده **PostgreSQL 16** و کش **Redis 7** تشکیل شده و با **Docker Compose**، **Gunicorn** و **Nginx** آماده استقرار است.

> **یادداشت:** دامنه قبلی (`vitrinsbz.ir`) در حال حاضر فعال نیست؛ سورس کامل پروژه برای اجرا، بررسی و استقرار مجدد در همین مخزن گیت‌هاب نگهداری می‌شود.

### امکانات کلیدی

* **کاتالوگ محصولات:** دسته‌بندی‌ها، محصولات، تنوع رنگ و سایز، تصاویر گالری، آدرس‌های مبتنی بر `slug`، فیلتر و صفحه‌بندی، و سیستم نظرات با تایید مدیر (`is_published`).
* **علاقه‌مندی‌ها (Wishlist):** افزودن و حذف محصولات محبوب کاربر.
* **سبد خرید و کد تخفیف:** مدیریت اقلام سبد خرید و اعتبارسنجی/اعمال کد تخفیف.
* **سفارش‌ها:** ثبت سفارش با کد یکتا، مشاهده جزئیات و تاریخچه، و لغو سفارش.
* **احراز هویت و حساب کاربری:** احراز هویت با **JWT** (Simple JWT همراه با rotate و blacklist)، پشتیبانی از CSRF/Session، پروفایل کاربری و مدیریت چند آدرس ارسال.
* **مستندسازی API:** تولید خودکار مستندات OpenAPI با `drf-spectacular` در محیط توسعه.
* **رابط کاربری فارسی (RTL):** طراحی‌شده با React 19، Tailwind CSS 4 و فونت Vazirmatn.
* **DevOps و CI/CD:** ایمیج‌های Docker چندمرحله‌ای، پروکسی معکوس Nginx، پایپ‌لاین GitHub Actions شامل بررسی فرمت/لینت، مایگریشن‌ها، تست‌های `pytest` و ساخت/انتشار ایمیج روی GHCR.

### اجرای سریع با Docker Compose

```bash
git clone https://github.com/Rasoul0786/vitrin.git
cd vitrin
cp backend/.env.example backend/.env
# مقادیر محیطی داخل backend/.env را تنظیم کنید
docker compose --profile development up --build
```

* آدرس API: `http://localhost:8000/api/`
* آدرس فرانت‌اند: `http://localhost:5173/`

### بررسی کیفیت کد و تست‌ها

```bash
cd backend
black --check .
isort --check-only .
flake8 .
python manage.py check
python manage.py makemigrations --check --dry-run
pytest --cov=users --cov=products --cov=cart --cov=orders --cov-report=term-missing
```

### محدودیت‌های شناخته‌شده

* درگاه پرداخت آنلاین هنوز پیاده‌سازی نشده است.
* مسیرهای تماس با ما، خبرنامه و تغییر رمز عبور در فرانت‌اند هنوز به URLهای بک‌اند متصل نشده‌اند.
* قبل از فعال‌سازی `SECURE_SSL_REDIRECT=True` در محیط Production، بلوک HTTPS (پورت ۴۴۳) و گواهی SSL در `nginx/default.conf` باید تنظیم شود.
* در حال حاضر فایل مجوز (`LICENSE`) در مخزن قرار ندارد.

### Run Locally Without Docker (Windows PowerShell)

No PostgreSQL or Redis container is required for local development — `config.settings.development` automatically falls back to **SQLite (`db.sqlite3`)** and **in-memory cache (`LocMemCache`)** when `USE_SQLITE=1` is set (or when running outside Docker with `DATABASE_URL` unset or pointing to `db`):

```powershell
cd backend
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements\development.txt
$env:USE_SQLITE = "1"
python manage.py makemigrations --check --dry-run
python manage.py migrate
python manage.py runserver
```

> On Linux/macOS, activate with `source .venv/bin/activate` and run `export USE_SQLITE=1`.