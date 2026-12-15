def pizza_rewards(customers, min_orders, min_price):
    return {customer for customer, orders in customers.items() if sum(1 for order in orders if order >= min_price) >= min_orders}


# """Example reward 1
# Make at least 5 orders of at least 20$ each and get a free pizza!"""
# min_orders = 5
# min_price = 20
# customers = {
# "John Doe" : [22, 30, 11, 17, 15, 52, 27, 12], # Only has four orders of 20$ or more, so no pizza
# "Jane Doe" : [5, 17, 30, 33, 40, 22, 26, 10, 11, 45] # Has six orders of 20$ or more, which means FREE PIZZA!
# }

# print(pizza_rewards(customers, min_orders, min_price))

# """Example reward 2
# Make at least 2 orders of at least 50$ each and get a free pizza!"""
# min_orders = 2
# min_price = 50
# customers = {
# "Joey Bonzo" : [22, 67, 53, 29], # Has two orders of 50$ or more, which means FREE PIZZA!
# "Jennifer Bonzo" : [51, 19] # Only has one order of 50$ or more, so no pizza
# }

# print(pizza_rewards(customers, min_orders, min_price))

# """Example reward 3
# Make at least 3 orders of at least 15$ each and get a free pizza!"""
# min_orders = 3
# min_price = 15
# customers = {
# "Natsumi Sakamoto" : [15, 15, 14], # Only has two orders of 15$ or more, so no pizza
# "Gorou Hironaka" : [15, 15, 15], # Has three orders of 15$ or more, which means FREE PIZZA!
# "Shinju Tanabe" : [120, 240], # Only has two orders of 15$ or more, so no pizza
# }

# print(pizza_rewards(customers, min_orders, min_price))