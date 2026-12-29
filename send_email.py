import smtplib
from datetime import datetime
import pandas
import random

my_email = "rakeshgowda36@gmail.com"
password = "samegluqufgodmhl"

now = datetime.now()
day_of_week = now.weekday()

if day_of_week == 1:
    with open("quotes.txt") as quotes:
       all_quote = quotes.read()
       quote = all_quote.splitlines()
       list_quote = [line.strip() for line in quote]
       random_quote = random.choice(list_quote)
       

    with smtplib.SMTP("smtp.gmail.com") as connection:
        connection.starttls()
        connection.login(user=my_email, password=password)
        connection.sendmail(from_addr=my_email, to_addrs="rakesh.bk@jyothyit.ac.in",
                            msg=f"subject:Motivational Quote\n\n{random_quote}")
