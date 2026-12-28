# [SERVICE LAYER]
# [IMPORT] Mengimpor class Customer dari models
from .models import Customer

# [SERVICE LAYER]
# [SERVICE] Membuat data Customer
def create_customer(name, phone, email):
    # [OBJECT CREATION] Membuat objek Customer
    customer = Customer(name, phone, email)
    return customer