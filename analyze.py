def analyze_sales(list_sales):
    sum_sales = sum(list_sales)
    if len(list_sales) == 0:
        average = 0
        max_sales = 0
        min_sales = 0
    else:
        average = sum_sales / len(list_sales)
        max_sales = max(list_sales)
        min_sales = min(list_sales)
    dict_sales = {"sum_sales" : sum_sales,
                  "average_sales" : average,
                  "max_sales" : max_sales,
                  "min_sales" : min_sales,
                  }
    return dict_sales


list_sales = []
while True:
    sales = input("Enter your sales:(Enter exit)")
    if sales == "exit":
        break
    list_sales.append(int(sales))
    
dict_final_sales = analyze_sales(list_sales)
for key,value in dict_final_sales.items():
    print(f"{key}:{value}")

