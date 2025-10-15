# Royal Cars - Car Rental Website

A fully responsive car rental website built with **Django**, **Bootstrap**, and **jQuery**.  
This project demonstrates CRUD operations, image handling, admin panel management, and interactive UI components like carousels and dropdown menus.

---

## 🚗 Features

- **Car Management**: Admin panel to add, edit, and delete cars with images, descriptions, and pricing.
- **Responsive Layout**: Works seamlessly on desktop, tablet, and mobile.
- **Interactive Components**:
  - Owl Carousel for team and vendor sections
  - Dropdown menus for navigation
  - Page-specific headers using Django template blocks
- **Pages**:
  - Home
  - About
  - Service
  - Car Listing, Detail & Booking
  - Team & Testimonial
  - Contact
- **Static & Media Handling**: Proper usage of Django `static` and `media` directories.
- **Template Inheritance**: Base template with blocks for title, page header, and content.

---

## 🛠 Tech Stack

- **Backend**: Django (Python)
- **Frontend**: HTML, CSS, Bootstrap 4, jQuery, Font Awesome
- **Database**: SQLite (default)
- **Other Libraries**: Owl Carousel, Tempus Dominus, Animate.css

---

## ⚙️ Installation & Setup

1. **Clone the repository**:

```bash
git clone https://github.com/Edorass/car_rental_project.git
cd car_rental_project

2. Create a virtual environment (recommended):

python -m venv venv
source venv/bin/activate   # Linux/Mac
venv\Scripts\activate      # Windows

3. Install dependencies:

pip install -r requirements.txt

4. Run migrations:

python manage.py migrate

5. Create superuser (optional, for admin access):

python manage.py createsuperuser

6. Run the development server:

python manage.py runserver

7. Open your browser and go to: http://127.0.0.1:8000

📂 Project Structure

car_rental_project/
├─ config/                 # Django project settings
├─ main/                   # Django app
│  ├─ templates/
│  │  ├─ includes/         # Navbar, footer, vendor, etc.
│  │  ├─ base.html
│  │  └─ page templates...
│  ├─ static/
│  │  ├─ css/
│  │  ├─ js/
│  │  ├─ img/
│  │  └─ lib/              # third-party libraries (Owl Carousel, Tempus Dominus, etc.)
│  ├─ models.py
│  └─ views.py
├─ manage.py
└─ requirements.txt

📸 Screenshots


![Home Page](https://raw.githubusercontent.com/Edorass/car_rental_project/main/screenshots/home.png)
![About Page](https://raw.githubusercontent.com/Edorass/car_rental_project/main/screenshots/about.png)
![Car Listing](https://raw.githubusercontent.com/Edorass/car_rental_project/main/screenshots/cars.png)

✅ License

This project is for educational and portfolio purposes. You can modify and reuse the code.

