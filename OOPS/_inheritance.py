class Iphone13:
    def gallery(self):
        print("gallery")

class Iphone14(Iphone13):
    def gallery_extendable(self):
        print("gallery in gallery_extendable")

class Iphone15(Iphone14):
    def gallery_extendable_256(self):
        print("gallery in gallery_extendable_256")


obj1 = Iphone14()
obj1.gallery()
obj1.gallery_extendable()

obj2 = Iphone15()
obj2.gallery_extendable_256()