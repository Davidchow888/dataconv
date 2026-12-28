import csv
import os
import sys
from pathlib import Path
from django.conf import settings
from django.core.wsgi import get_wsgi_application
import django
from datetime import datetime
from django.core.exceptions import ValidationError

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')  
application = get_wsgi_application()

from datacon.models import Product
from datacon.models import Customer
from datacon.models import Salestrx

BASE_DIR = Path(__file__).resolve().parent
if str(BASE_DIR) not in sys.path:
    sys.path.insert(0, str(BASE_DIR))
django.setup()

def main():

    print("Program Start...\n")

    with open('output_product.csv', 'w', newline='') as file:
        writer = csv.writer(file)
        writer.writerow(['Code', 'Description','Stock_on_hand','Launch_date'])

        count=0
        for item in Product.objects.all():
            writer.writerow([item.code, item.description, item.stock_on_hand, item.launch_date])
            count = count + 1
    print("Export Product records=", count)

    with open('output_customer.csv', 'w', newline='') as file:
        writer = csv.writer(file)
        writer.writerow(['Code', 'Name','Joined_date'])

        count=0
        for item in Customer.objects.all():
            writer.writerow([item.code, item.name, item.joined_date])
            count = count + 1
    print("Export Customer records=", count)

    with open('output_sales_trx.csv', 'w', newline='') as file:
        writer = csv.writer(file)
        writer.writerow(['Customer', 'Product','Trx_date','Trx_amount'])

        count=0
        for item in Salestrx.objects.all():
            writer.writerow([item.customer, item.product, item.trx_date, item.trx_amount])
            count = count + 1
    print("Export Sales Trx records=", count)    

    print("\nProgram End...")

if __name__ == '__main__':
    main()
