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

    inputfile1='./input_product.csv'
    inputfile2='./input_customer.csv'
    inputfile3='./input_salestrx.csv'
    Salestrx.objects.all().delete()
    Product.objects.all().delete()
    Customer.objects.all().delete()

    print("Program Start...\n")

    print("Processing input file Product:")
    if not os.path.exists(inputfile1):   
        print("Product file not exists")
    else:
        with open(inputfile1, newline='') as file:
            read_file = csv.reader(file)
            count = 0
            count_success = 0

            for record in read_file:
                count = count + 1
                if count != 1:    #First row is header text, will be ignored
                    errors = []
                    try:
                        value = int(record[2])
                        if value < 0:
                            raise ValueError("The stock on hand must be >= 0.")
                    except (ValueError, TypeError) as e:
                        errors.append(f"Qty error: {e}")
                    try:
                        parsed_date = datetime.strptime(record[3], "%Y-%m-%d").date()
                    except ValueError as e:
                        errors.append(f"Date error: {e}")
                    if errors:
                        for err in errors:
                            print(f"<<Validation error>>: {err}")
                        print(f" {count-1 : 04d} ", record)   #Print the error rejected with error
                        continue

                    Product.objects.create(
                        code=record[0],
                        description=record[1],
                        stock_on_hand=value,
                        launch_date=parsed_date
                    )
                    count_success = count_success + 1
            print(">>>Product Result: Total records=", count-1, ", Success imported records=", count_success, ", Rejected records= ", count-1-count_success)

    print("\n")
    print("Processing input file Customer:")
    if not os.path.exists(inputfile2):   
        print("Customer file not exists")
    else:
        with open(inputfile2, newline='') as file:
            read_file = csv.reader(file)
            count = 0
            count_success = 0

            for record in read_file:
                count = count + 1
                if count != 1:    #First row is header text, will be ignored
                    errors = []
                    try:
                        parsed_date = datetime.strptime(record[2], "%Y-%m-%d").date()
                    except ValueError as e:
                        errors.append(f"Date error: {e}")

                    if errors:
                        for err in errors:
                            print(f"<<Validation error>>: {err}")
                        print(f" {count-1 : 04d} ", record)   #Print the error rejected with error
                        continue

                    Customer.objects.create(
                        code=record[0],
                        name=record[1],
                        joined_date=parsed_date
                    )
                    count_success = count_success + 1
            print(">>>Customer Result: Total records=", count-1, ", Success imported records=", count_success, ", Rejected records= ", count-1-count_success)

    print("\nProcessing input file Sales Trx:")
    if not os.path.exists(inputfile3):   
        print("Sales Trx file not exists")
    else:
        with open(inputfile3, newline='') as file:
            read_file = csv.reader(file)
            count = 0
            count_success = 0

            for record in read_file:
                count = count + 1
                if count != 1:    #First row is header text, will be ignored
                    errors = []
                    try:
                        parsed_date = datetime.strptime(record[2], "%Y-%m-%d").date()
                    except ValueError as e:
                        errors.append(f"Date error: {e}")
                    try:
                        customer_obj = Customer.objects.get(code=record[0])
                    except Customer.DoesNotExist as e:
                        errors.append(f"Customer Forigen key not exist: {e}")
                    try:
                        product_obj = Product.objects.get(code=record[1])
                    except Product.DoesNotExist as e:
                        errors.append(f"Product Forigen key not exist: {e}")
                    if errors:
                        for err in errors:
                            print(f"<<Validation error>>: {err}")
                        print(f" {count-1 : 04d} ", record)   #Print the error rejected with error
                        continue

                    Salestrx.objects.create(
                        customer=customer_obj,
                        product=product_obj,
                        trx_date=parsed_date,
                        trx_amount=record[3]
                    )
                    count_success = count_success + 1

            print(">>>Sales trx Result: Total records=", count-1, ", Success imported records=", count_success, ", Rejected records= ", count-1-count_success)

    print("\nProgram End...")

if __name__ == '__main__':
    main()
