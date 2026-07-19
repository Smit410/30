class India:
    def capital(self):
        print("New Delhi")
    def lang(self):
        print("Hindi") 
    def curr(self):
        print("Rupees")
class NZ:
    def capital(self):
        print("Wellington")
    def lang(self):
        print("English") 
    def curr(self):
        print("NZ Dollar")
obj=India()
obje=NZ()
for country in (obj, obje):
    country.capital()
    country.lang()
    country.curr()