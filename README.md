# Amazon Price Tracker

get the price of whichever product you want from amazon, check if it's lower than the price we're willing to pay if yes it sends us an email with the product name/description,
current price and link to buy it. 

I used requests, Beautiful soup, os and dotenv
add "EMAIL_ADDRESS", "EMAIL_PASSWORD" and "SMTP_ADDRESS" in a seperate .env file.
run main.py

# Amazon Price Tracker

A Python script that watches the price of an Amazon product and emails you when it drops below the price you're willing to pay.

## How it works

1. The script fetches the product page from Amazon and reads the current price.
2. It compares that price with your target price.
3. If the price is lower, it sends you an email with the product name or description, the current price, and a link to buy it.

## Built with

- Python
- `requests` to download the product page
- `beautifulsoup4` to read the price and product details from the page
- `os` and `python-dotenv` to load your email settings from a `.env` file
- `smtplib` to send the email 

## Setup

1. Download or clone this repository.
2. Install the libraries with pip: `requests`, `beautifulsoup4`, and `python-dotenv`.
3. Create a file named `.env` in the project folder and add these three settings:
   - `EMAIL_ADDRESS`: the email address the alert is sent from
   - `EMAIL_PASSWORD`: the password for that email account
   - `SMTP_ADDRESS`: the SMTP server of your email provider
4. Set the product link and your target price in `main.py`.

## How to run

Run `main.py`.
