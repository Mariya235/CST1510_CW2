
# Website Visitors and Laptop Prices Dashboard

## Project Description

This project is an interactive web application developed using Python,
Pandas, SQLite, bcrypt and Streamlit. It allows users to register,
log in, analyse datasets and manage laptop records.

## Datasets

The application uses two datasets:

- Website Visitors: Contains 12,330 records about website activity
  and visitor behaviour.
- Laptop Prices: Contains 1,303 records about laptop specifications,
  brands and prices.

## Features

- User registration and login
- Password hashing using bcrypt
- Protected dashboard
- Dataset selection
- Interactive data filtering
- Bar charts and numerical metrics
- SQLite database
- CRUD operations for laptop records

## Libraries Used

- Pandas
- Streamlit
- SQLite3
- bcrypt


## Project Structure

- dashboard2.py: Main application code
- website_visitors.csv: Website visitor dataset
- laptop_prices.csv: Laptop price dataset
- app.db: SQLite database created automatically
- requirements.txt: Required Python libraries
- .gitignore: Excludes sensitive and unnecessary files
- README.md: Project information and instructions

## Testing

- Register a new user.
- Log in using correct credentials.
- Attempt to log in with an incorrect password.
- Switch between both datasets.
- Test the dashboard filters.
- Create, read, update and delete laptop records.
- Log out and check that the dashboard is protected.

## Security

Passwords are hashed using bcrypt before being stored.
Parameterised SQL queries help prevent SQL injection.
The database file is excluded from GitHub.

## Dataset Sources

- Website Visitors:
  https://archive.ics.uci.edu/dataset/468/online

- Laptop Prices:
  https://github.com/andiazfar/data_vis_w_laptops/blob/master/laptops.csv

## Future Improvements

- Add CRUD operations for website visitor records.
- Add different user roles and permissions.
- Include additional charts and filters.

## Author

Name: Mariya Midhat

Student ID: M01150944

Module: CST1510
