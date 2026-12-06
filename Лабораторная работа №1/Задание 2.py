V_of_disk_in_b = 1.44 * (1024**2)
pages = 100
lines = 50
symbols = 25
V_of_symbol_in_b = 4

V_of_book_in_b = symbols * lines * pages * V_of_symbol_in_b
print("Количество книг, помещающихся на дискету:", int(V_of_disk_in_b // V_of_book_in_b))
