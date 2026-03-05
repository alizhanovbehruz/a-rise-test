# 🍫 Chocolate Factory — Mini MRP System

A minimal Manufacturing Resource Planning (MRP) system built with Django.  
Tracks raw material inventory, defines Bills of Materials, and manages production orders with atomic stock transactions.

---

## Tech Stack

- **Backend:** Python / Django 6.x
- **Database:** SQLite (default)
- **Frontend:** HTML + Bootstrap 5 + IBM Plex fonts
- **Auth:** Django Admin

---

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/alizhanovbehruz/a-rise-test.git
cd chocolate-factory
```

### 2. Create and activate virtual environment

```bash
python -m venv venv

# Windows
venv\Scripts\activate

# macOS / Linux
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Apply migrations

```bash
python manage.py migrate
```

### 5. Create superuser (for Django Admin)

```bash
python manage.py createsuperuser
```

### 6. Load demo data

```bash
python demo_values.py
```

This will create:
- **Sugar** — 1000g in stock
- **Cocoa Powder** — 600g in stock
- **Dark Chocolate** — 0 pcs in stock
- **Bill of Materials** for Dark Chocolate (20g Sugar + 50g Cocoa per unit)
- **Manufacturing Order** — produce 5 units

### 7. Run the development server

```bash
python manage.py runserver
```

Open [http://127.0.0.1:8000](http://127.0.0.1:8000) in your browser.

---

## Project Structure

```
chocolate/
├── apps/
│   ├── products/        # Product & inventory management
│   ├── boms/            # Bill of Materials
│   └── manufactures/    # Manufacturing Orders + produce logic
├── core/                # Django settings & root URLs
├── templates/           # HTML templates
├── static/              # CSS & static files
├── demo_values.py       # Demo data loader
├── db.sqlite3           # Db
├── requirements.txt     # packages
└── manage.py

```

---

## Key URLs

| URL | Description |
|-----|-------------|
| `/products/` | Product list with stock levels |
| `/products/create/` | Add new product |
| `/bom/` | Bill of Materials list |
| `/bom/create/` | Create new BoM with ingredients |
| `/manufactures/` | Manufacturing Orders list |
| `/manufactures/create/` | Create new order |
| `/manufactures/<id>/produce/` | Confirm & produce |
| `/admin/` | Django Admin panel |

---

## Core Logic — Production Flow

When a user triggers **Produce** on a Manufacturing Order:

1. The system fetches the Bill of Materials for the product
2. Locks the ingredient rows using `SELECT FOR UPDATE` (prevents race conditions)
3. Validates that all ingredients have sufficient stock
4. If any ingredient is insufficient — raises an error, **nothing is changed**
5. If all stock is sufficient — deducts ingredients and adds finished goods in a **single atomic transaction**

```
Produce 5x Dark Chocolate
  → requires: 100g Sugar, 250g Cocoa
  → checks stock
  → Sugar: 1000g ✓  Cocoa: 600g ✓
  → Sugar: 1000 - 100 = 900g
  → Cocoa: 600 - 250 = 350g
  → Dark Chocolate: 0 + 5 = 5 pcs
  → all in one atomic transaction ✅
```

---

## Assumptions

- One Bill of Materials per finished product (OneToOne)
- Ingredients and finished goods are both `Product` instances — differentiated by context (BoM presence)
- Stock cannot go negative — enforced at both DB level (`CheckConstraint`) and application level
- `select_for_update()` is used to prevent concurrent production orders from overshooting stock
- Units are fixed choices: `g`, `pcs`, `liters`

---

## Admin Panel

All models are registered in Django Admin with inline editing:

- **Products** — searchable, filterable by unit
- **Bill of Materials** — with inline ingredient editing
- **Manufacturing Orders** — filterable by status