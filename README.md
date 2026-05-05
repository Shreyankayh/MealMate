# MealMate 🍔🚴‍♂️

MealMate is a full-stack food delivery web application built with **Django**. It provides a seamless platform for customers to browse restaurants, add items to their cart, and place orders, while offering a dedicated administrative dashboard for restaurant owners to manage their menus.

## ✨ Features

* **Role-Based Access Control (RBAC):** Distinct workflows and interfaces for Customers and Administrators.
* **Customer Portal:** Browse restaurants, view dynamic menus, and a functional shopping cart experience.
* **Admin Dashboard:** Secure interface for restaurant owners to add, update, or delete restaurants and menu items.
* **Dynamic Data:** Fully relational SQLite database handling Users, Restaurants, Categories, MenuItems, and Orders.
* **Responsive UI:** Clean, modern, and user-friendly interface built with custom CSS.

## 🛠️ Technology Stack

* **Backend:** Python, Django
* **Database:** SQLite (default Django DB)
* **Frontend:** HTML5, CSS3, Django Templates
* **Version Control:** Git

## 🚀 How to Run Locally

1. **Clone the repository:**
   ```bash
   git clone https://github.com/Shreyankayh/MealMate.git
   cd MealMate
   ```

2. **Create and activate a virtual environment (optional but recommended):**
   ```bash
   python -m venv myenv
   myenv\Scripts\activate
   ```

3. **Install dependencies:**
   *(Ensure you install Django if you haven't already)*
   ```bash
   pip install django
   ```

4. **Run Database Migrations:**
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

5. **Start the Development Server:**
   ```bash
   python manage.py runserver
   ```
6. Open your browser and navigate to `http://127.0.0.1:8000/`.

## 📸 Screenshots
*(You can add screenshots of your project here by uploading them to the `media` folder and linking them)*

---
*Developed as an internship project by Shreyanka Y H.*
