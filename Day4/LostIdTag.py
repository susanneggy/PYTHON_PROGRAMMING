product=input("Enter list of product:").split()
all_ids=set(product)
duplicates=set()
for id in product:
    if product.count(id)>1:
        duplicates.add(id)
lost_ids=all_ids-duplicates
print("Lost IDs:",lost_ids)        

