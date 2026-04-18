# oop_masalala



class Telefon:
    def __init__(self, brand, model, xotira, narx):
        self.brand = brand
        self.model = model
        self.xotira = xotira
        self.narx = narx

    def call(self, number):
        return f"{number} raqamiga qo‘ng‘iroq qilinmoqda"

    def get_price_with_discount(self, percent):
        return self.narx - (self.narx * percent / 100)


phone1 = Telefon("Samsung", "Galaxy S21", "128GB", 800)

print(phone1.call("+998901234567"))
print(phone1.get_price_with_discount(10))
