def analyze_sales(list_sales) :
    sum_sales = 0
    for i in list_sales :
        sum_sales += i
    average = sum_sales / len(list_sales)
    max_sales = max(list_sales)
    min_sales = min(list_sales)
    dict_sales = {"sum_sales" : sum_sales,
                  "average_sales" : average,
                  "max_sales" : max_sales,
                  "min_sales" : min_sales,
                  }
    for key,value in dict_sales.items():
        print(f"{key}:{value}")
list_sales = []
while True :
    sales = int(input("Enter your sales:(Enter 0 to exit)"))
    if sales == 0 :
        break
    list_sales.append(sales)
analyze_sales(list_sales)
