Smart Price Comparator

Smart Price Comparator is a Python-based web application designed to compare product prices across multiple e-commerce platforms such as Amazon, Flipkart, and Snapdeal.
The application allows users to search for a product and view real-time pricing results in a clean, responsive interface.

Overview

The project leverages Flask as the backend framework and uses web scraping techniques to extract product information including titles, prices, and purchase links from multiple sources.
Users can enter a product name, and the application fetches and displays comparative results, enabling informed purchasing decisions quickly and efficiently.

Features

Real-time price comparison across major e-commerce websites.

Clean and responsive user interface built with HTML and CSS.

Fast and lightweight backend powered by Flask.

Intelligent extraction of product titles, prices, and links using BeautifulSoup.

Organized results display with site-wise categorization.

Scalable structure allowing easy integration of more e-commerce sources.

Technology Stack
Component	Technology
Frontend	HTML, CSS
Backend	Python (Flask)
Web Scraping	BeautifulSoup, Requests
Templating Engine	Jinja2
Version Control	Git
Deployment (Optional)	Render / Streamlit / Heroku
Project Structure
price-comparison-app/
│
├── app.py                # Main Flask application
├── scraper.py            # Web scraping logic
├── templates/
│   ├── index.html        # Search page
│   └── result.html       # Result display page
├── static/
│   └── style.css         # Optional external stylesheet
├── requirements.txt      # Python dependencies
└── README.md             # Project documentation

Installation and Setup

Follow the steps below to set up and run the application locally.

1. Clone the Repository
git clone https://github.com/<your-username>/smart-price-comparator.git
cd smart-price-comparator

2. Create a Virtual Environment (Recommended)
python -m venv venv
source venv/bin/activate       # For Linux/Mac
venv\Scripts\activate          # For Windows

3. Install Required Dependencies
pip install -r requirements.txt

4. Run the Application
python app.py

5. Access the Application

Open a browser and navigate to:

http://127.0.0.1:5000/

Usage

Enter a product name in the search bar on the homepage.

The application scrapes price details from supported platforms.

The results page displays each product’s price, source, and a link to purchase directly.

Future Enhancements

Integration with additional e-commerce platforms.

API-based data retrieval for faster and more reliable performance.

Advanced filtering and sorting options.

User authentication for personalized price alerts.

Historical price tracking and trend analysis.

License

This project is licensed under the MIT License
.

Repository Details

Repository Name: smart-price-comparator
Description: A Flask-based web scraping application that compares product prices across multiple e-commerce platforms in real time.