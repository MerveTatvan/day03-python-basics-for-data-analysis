print("Day 03 - Python Basics for Data Analysis")
#list örneği
sales = [1200, 3400, 560, 2300, 1800]

print(sales) #listenin tamamını yazdırır.
print(sales[0]) #ilk elemanı yazdırır.

#tuple örneği
months = ("January", "February", "March")
print(months)

#set örneği
cities = {"Istanbul", "Ankara", "Istanbul", "Izmir"} 
print(cities)
#tekrarlı verileri otomatik siler, sırasızdır .


#dıct örneği
#key-value yapısı
product = {
    "name": "Laptop",
    "price": 25000,
    "stock": 10
}

print(product["price"])
#sadece price değerini yazdırır.

#koşul + mantık
price = 25000
stock = 10

if price > 20000 and stock > 0:
    print("Satışa uygun, pahalı ürün")
else:
    print("Kontrol gerekli")


#for döngüsü
for s in sales:
    print(s)
    #sales her elemanı tek tek gezer.

#sayım + filtreleme 
high_sales = []
#boş bir liste oluşturduk , filtrelenen verileri buraya atacağız.

for s in sales:
    if s > 2000:
        high_sales.append(s)

print(high_sales)

