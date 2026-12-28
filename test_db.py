# import psycopg
#from repositories.product_repository import save_product

#password = input ("Password PostgreSQL: ")
#with psycopg.connect(
#    host = "localhost",
#    port = 5432, 
#    dbname = "highbury",
#    user = "postgres",
#    password = password,
#) as conn:
#    product_id = save_product(
#        conn,
#        "Lemari dua pintu",
#        "tinggi: 100, lebar: 50, bahan: kayu jati",
#        1000000,
#        None,
#        True,
#    )
#    print(f"Produk tersimpan dengan id {product_id}")