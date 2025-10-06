# Online sales analysis


### 1. Klasa `Product`

Polja klase:
- `name` – naziv proizvoda
- `price` – cijena proizvoda
- `quantity` – broj dostupnih proizvoda

Metode:
- `display_info()` – informacije o proizvodu.
- `update_quantity(new_quantity)` – promjena količine proizvoda.


### 2. Klasa `ProductManager`

Polja klase:
- `products` – lista dostupnih proizvoda

Metode:
- `add_product(product)` – dodaje proizvod u listu.
- `display_products()` – prikazuje listu svih proizvoda.
- `total_value()` – ukupna vrijednost svih proizvoda.
- `remove_product_by_name(name)` – uklanja proizvod iz liste prema imenu.


### 3. Klasa `Cart`

Polja klase:
- `cart_items` – lista proizvoda u korpi

Metode:
- `add_items(product)` – dodavanje proizvoda u korpu.
- `total_cart_price()` – ukupna vrijednost proizvoda u korpi.
- `display_cart_items()` – prikazuje listu proizvoda u korpi.