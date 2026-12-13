def calculate_price(total, discount=10):
    discount_amount = (total * discount) / 100
    final_total = total - discount_amount
    return final_total


price = int(input("enter price:"))
discount = input("enter discount:(Optional)")
if discount:
    print("Final price after discount:",calculate_price(price, int(discount)))
else:
    print("Discount %10:",calculate_price(price))