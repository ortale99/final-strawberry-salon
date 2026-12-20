# Strawberry Beauty Salon

## Project Overview

Strawberry Beauty Salon is a web-based appointment scheduling application developed using Python and Django. The purpose of this application is to provide a simple and organized way for customers to schedule beauty appointments and view or cancel existing appointments.

## Application Features

- Enter customer names and phone numbers.
- Select from eight different salon services.
- View service prices.
- Select an appointment date and time.
- Book appointments.
- View upcoming appointments.
- Cancel existing appointments.
- Store customer and appointment information using an SQLite database.

## System Requirements

- Python 3.14 recommended
- Internet connection for installing dependencies
- Terminal or command prompt
- Web browser

## Installation and Setup Instructions

### Step 1: Download the Project

1. Click the green **Code** button on this GitHub repository.
2. Select **Download ZIP**.
3. Extract the ZIP file.
4. Open the extracted project folder in VS Code or another code editor.
5. Open a terminal inside the project folder containing `manage.py`.

### Step 2: Create a Virtual Environment

Run the following command:

`python -m venv .venv`

### Step 3: Activate the Virtual Environment

For Mac or Linux:

`source .venv/bin/activate`

For Windows Command Prompt:

`.venv\Scripts\activate.bat`

For Windows PowerShell:

`.\.venv\Scripts\Activate.ps1`

### Step 4: Install Dependencies

Run the following command:

`python -m pip install -r requirements.txt`

This installs Django and the required supporting packages.

### Step 5: Set Up the Database

Run:

`python manage.py migrate`

This automatically creates the SQLite database, creates the required database tables, and adds all eight salon services with their corresponding prices.

No manual database setup or service entries are necessary.

### Step 6: Start the Application

Run:

`python manage.py runserver`

Keep the terminal running while using the application.

### Step 7: Open the Application

Open a web browser and navigate to:

http://127.0.0.1:8000/

The Strawberry Beauty Salon appointment scheduling page should appear.

## Testing the Application

To test the main features:

1. Enter a sample customer name, such as Jane Doe.
2. Enter a sample phone number.
3. Select a salon service from the dropdown menu.
4. Select an appointment date and time.
5. Click Book Appointment.
6. Verify that the appointment appears under Upcoming Appointments.
7. Refresh the page to confirm that the appointment was saved.
8. Click Cancel Appointment to remove the appointment.

## Available Salon Services

| Service | Price |
|---|---:|
| Haircut | $35.00 |
| Hair Coloring | $85.00 |
| Manicure | $30.00 |
| Pedicure | $40.00 |
| Gel Nails | $45.00 |
| Facial | $55.00 |
| Eyebrow Wax | $15.00 |
| Lash Extensions | $90.00 |

## Troubleshooting

If port 8000 is already in use, run:

`python manage.py runserver 8001`

Then open:

http://127.0.0.1:8001/

If the service dropdown is empty, make sure all database migrations have been applied using:

`python manage.py migrate`

If Django cannot be found, make sure the virtual environment is activated and the dependencies have been installed.

## Technologies Used

- Python
- Django
- HTML
- CSS
- SQLite
- GitHub

## Developer

Alejandra Ortega

Ivy Tech Community College

Software Development Final Project
