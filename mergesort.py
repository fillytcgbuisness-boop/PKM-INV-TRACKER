# merge sort 
def merge_sort(products, sort_by):

    # stops when list has 1 or less propducts
    if len(products) <= 1:
        return products

    #finds middle of the list
    middle = len(products) // 2

    left_half = products[:middle]#take everything from left side of prod list to middle
    right_half = products[middle:]#take all from middle prod list to end

    # continues the sort till 1 left in products
    left_half = merge_sort(left_half, sort_by)
    right_half = merge_sort(right_half, sort_by)
    return merge(left_half, right_half, sort_by)

def get_sort_value(product, sort_by):

    if sort_by == "market_value":
        return product.market_value

    elif sort_by == "purchase_price":
        return product.purchase_price

    elif sort_by == "quantity":
        return product.quantity

    
#combines two sorted items into 1
def merge(left_half, right_half, sort_by):

    sorted_list = []

    left = 0
    right = 0

    #makes sure sort doesnt go over the length of the two halfs
    while left < len(left_half) and right < len(right_half):

        left_product = left_half[left] #left and right are the counters / current index positions
        right_product = right_half[right]


        #if left product is larger than right add left to the list
        if get_sort_value(left_product, sort_by) <= get_sort_value(right_product, sort_by):
            sorted_list.append(left_product)
            left += 1


        #if right item is larger then add right item to the list next
        else:
            sorted_list.append(right_product)
            right += 1

    return sorted_list