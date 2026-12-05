#Receipt printer

def validate_receipt(tax, products):
    """check the edge cases"""
    errors = []
    if tax < 0:
        errors.append('tax can not be less than 0')
    if not products:
        errors.append('provide products to print the receipt')
    for name, data in products.items():
        display_name = name
        if name == '':
            errors.append('product name can not be empty')
            display_name = 'empty product'
        if not data:
            errors.append(f'please provide {display_name} data')
            continue
        for key in ('unit_price', 'quantity'):
            if key in data:
                if data[key] <= 0:
                    errors.append(f'{display_name} {key} can not be less than or equal 0')
            else:
                errors.append(f'there is no {key} key in {display_name}')
    if errors:
        raise ValueError('\n'.join(errors))
    return tax, products 
#validate_receipt(-5, {})                                           # expected: 2 messages
#validate_receipt(10, {})                                           # expected: 1 message
#validate_receipt(-5, {'milk': {'unit_price': 5, 'quantity': 2}})   # expected: 1 message
validate_receipt(10, {'': {'unit_price': 5}})                      # expected: 2 messages (name + missing quantity)
def calc_receipt(tax, products):
    """calculate receipt data"""
    valid_tax, valid_products = validate_receipt(tax, products)
    sub_total = 0
    added_product_total = {}
    for product_name, product_data in valid_products.items():
        product_total = product_data['unit_price'] * product_data['quantity']
        sub_total += product_total
        added_product_total[product_name] = { **product_data, 'product_total':product_total}
    tax_amount = sub_total * (valid_tax / 100)
    total = sub_total + tax_amount
    return {'products_with_totals':added_product_total, 
            'sub_total':sub_total, 
            'tax_rate':valid_tax, 
            'tax_amount':tax_amount, 
            'total':total}

def print_receipt(store_name, cashier_name, serial_number, tax, products):
    """format and print the receipt"""
    calc_data = calc_receipt(tax,products)
    name_width = max(len(name) for name in calc_data['products_with_totals'])+2
    width = 14
    print(f'Store Name: {store_name}')
    print(f'Cashier Name: {cashier_name}')
    print(f'Serial Number: {serial_number}')
    print(f"{'name':<{name_width}}|{'unit_price':<{width}}|{'quantity':<{width}}|{'product_total'}")
    for product_name, product_data in calc_data['products_with_totals'].items():
        unit_price = product_data['unit_price']
        quantity = product_data['quantity']
        product_total = product_data['product_total']
        print(f"{product_name:<{name_width}}|{unit_price:<{width}}|{quantity:<{width}}|{product_total}")
    print(f"sub_total = {calc_data['sub_total']}")
    print(f"tax_rate = {calc_data['tax_rate']}")
    print(f"tax_amount = {calc_data['tax_amount']}")
    print(f"total = {calc_data['total']}")

if __name__ == '__main__':
    print_receipt('Hozaifa Store', 'Ahmed', 123, -20,{})

