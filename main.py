import os
import requests
from smtplib import SMTP
from bs4 import BeautifulSoup
from dotenv import load_dotenv

load_dotenv()

my_email = os.getenv("EMAIL_ADDRESS")
my_password = os.getenv("EMAIL_PASSWORD")
smtp_address = os.getenv("SMTP_ADDRESS")

# add the url of whichever product you want to track
URL = "https://www.amazon.com/newline-Autofocus-Correction-NewEye-62/dp/B0DSJ8WYBM/ref=sxin_16_pa_sp_search_thematic-asin_sspa?cv_ct_cx=web%2Bcam&sbo=RZvfv%2F%2FHxDF%2BO5021pAnSA%3D%3D&sr=1-2-925d4041-2745-4edd-b995-62e9e595df4e-spons&aref=aNdOdv5MnB&sp_csd=d2lkZ2V0TmFtZT1zcF9zZWFyY2hfdGhlbWF0aWM"
# I used headers to make my request more human like
headers_dict = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/159.0.0.0 Safari/537.36",
    "Accept-Language": "en-US,en;q=0.5",
}

response = requests.get(url=URL, headers=headers_dict)

soup = BeautifulSoup(response.text, "html.parser")

# the price I got back from Amazon looks like this 2,168.77. So, I had to do come modifications, if your in USD
# remove this (.split(",")) and price_formatted line
price_tag = (soup.find(id="apex-pricetopay-accessibility-label")).getText()
price_without_currency = ((price_tag.split()[1])).split(",")
price_formatted = "".join(price_without_currency)
price_as_float = float(price_formatted)
print(price_as_float)


product_description = ((soup.find(id="productTitle")).getText()).strip()
print(product_description)

BUY_PRICE = 2200
if price_as_float < BUY_PRICE:
    with SMTP(smtp_address, port=587) as connection:
        connection.starttls()
        connection.login(user=my_email, password=my_password)
        connection.sendmail(from_addr=my_email,
                            to_addrs=my_email,
                            msg=f"Subject:Amazon Price Alert!\n\n{product_description} is now EGP {price_as_float}\n{URL}")
        print("email was sent")


