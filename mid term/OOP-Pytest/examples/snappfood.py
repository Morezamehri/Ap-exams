


class Seller:
    seller_count = 0
    
    
    def __init__(self, name, phone_number, address, foods, score, orders_in_progress, orders_completed):
        self.id = self.seller_count + 1
        self.seller_count += 1
        self.name = name
        self.phone_number = phone_number
        self.address = address
        self.foods = foods
        self.score = score
        self.orders_in_progress = orders_in_progress
        self.orders_completed = orders_completed
 

class Customer:
    def __init__(self, name, phone_number, address, orders_in_progress, orders_completed):
        self.name = name
        self.phone_number = phone_number
        self.address = address
        self.orders_in_progress = orders_in_progress
        self.orders_completed = orders_completed
        
        
class Order:
    def __init__(self, foods, customer, seller, status, date):
        self.foods = foods
        self.customer = customer
        self.seller = seller
        self.status = status
        self.date = date

            
            
class SnappFood:
    def __init__(self):
        self.sellers_counter = 0
        self.sellers = []
        self.customers = []
        self.orders_in_progress = []
        self.orders_completed = []
        
    def add_seller(self, seller):
        length = len(self.sellers)
        seller.id = length + 1
        self.sellers.append(seller)
        
    def add_customer(self, customer):
        self.customers.append(customer)
        
    def show_sellers_and_their_foods(self):
        for seller in self.sellers:
            print(f"Seller: {seller.name}, Foods: {', '.join(seller.foods)}")