def calculate_price(total, discount=10) :
    sum_total = (total * discount)/100
    final_total = total - sum_total
    return final_total
price = int(input("enter price:"))
discount = int(input("enter discount:"))
print(calculate_price(price,discount))