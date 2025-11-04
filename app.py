from flask import Flask, render_template, request, redirect, url_for, flash
from scraper_module import  scrape_product_snapdeal, scrape_product_amazon

app = Flask(__name__)
app.secret_key = 'your_secret_key'  # Required for session management (e.g., flash messages)

# Home page with search form
@app.route('/')
def home():
    return render_template('index.html')

# Login page
@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        
        # Here you would normally validate credentials against a database
        if username == "testuser" and password == "password":  # Example validation
            flash("Login successful!", "success")
            return redirect(url_for('home'))
        else:
            flash("Invalid username or password", "error")

    return render_template('login.html')

# Handle search requests
@app.route('/search', methods=['POST'])
def search():
    product_name = request.form['product_name']
    
    # Scrape product data from Amazon and Flipkart
    print(f"Searching for: {product_name}")
    amazon_products = scrape_product_amazon(product_name)
    snapdeal_products = scrape_product_snapdeal(product_name)
    
    # Combine results and sort by price after cleaning the price data
    combined_products = amazon_products + snapdeal_products

    def extract_price(price_str):
        try:
            return int(price_str.replace(',', '').replace('₹', '').strip())
        except ValueError:
            return float('inf')  # Push products without prices to the end

    combined_products.sort(key=lambda x: extract_price(x['price']))

    return render_template('results.html', products=combined_products, product_name=product_name)

if __name__ == '__main__':
    app.run(debug=True)
