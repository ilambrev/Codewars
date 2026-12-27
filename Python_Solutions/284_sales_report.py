def format_report(groups):
    report = []
    total = 0

    for group, products in sorted(groups.items(), key=lambda g: g[0]):
        group_total = sum(value for value in products.values())
        total += group_total
        
        group_text = f"Group: {group}"
        products_text = "\n".join(f"    Product: {product_id} Value: {' ' * (6 - len(str(value)))}{value}" for product_id, value in sorted(products.items(), key=lambda p: p[0]))
        
        report.append(group_text)
        report.append(products_text)
        report.append(f"    Group total:                {' ' * (6 - len(str(group_total)))}{group_total}\n")

    report.append(f"Total:                          {' ' * (6 - len(str(total)))}{total}")

    return "\n".join(report)


def generate_report(records):
    groups = {}

    for product_id, group_id, value in records:
        products = groups.setdefault(group_id, {})
        products[product_id] = products.get(product_id, 0) + value

    return format_report(groups)


# records = (
#     ("0001", "001", 12),
#     ("0012", "001", 1000),
#     ("0012", "001", 32),
#     ("0027", "007", 207),
#     ("0112", "007", 12119),
#     ("1009", "007", 200)
# )

# print(generate_report([]))
# print(generate_report(records[:1]))
# print(generate_report(records[:2]))
# print(generate_report(records))
