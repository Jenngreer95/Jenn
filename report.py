def get_orders_summary(data, from_, to, group_by, min_amount=None):
results = {}

for order in data:
order_date = order["orderDate"]

# date filter inclusive
if order_date < from_ or order_date > to:
continue

# calculate order amount
amount = 0
for item in order["items"]:
amount += item["quantity"] * item["unitPrice"]

# min amount filter
if min_amount is not None and amount < min_amount:
continue

# grouping key
if group_by == "day":
key = order_date
elif group_by == "customer":
key = order["customerId"]
else:
raise ValueError("group_by must be 'day' or 'customer'")

if key not in results:
results[key] = {
"key": key,
"count": 0,
"totalAmount": 0,
"avgAmount": 0,
}

results[key]["count"] += 1
results[key]["totalAmount"] += amount

# calculate averages
summary = []
for key in results:
group = results[key]
group["avgAmount"] = group["totalAmount"] / group["count"]
summary.append(group)

# sort by key ascending
summary.sort(key=lambda x: x["key"])

return summary
