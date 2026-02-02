def element_quantities(items):
    result = []
    
    for element, quantity in items.items():
        for i in range(quantity):
            result.append(element)
    
    return result