class Iphone_15:
    def __init__(self,size):
        self.size=size
    def camera(self):
        print("80mp camera quality")
    def get_det(self):
        print("Size =",self.size,)
        self.camera()
class Iphone_16(Iphone_15):
    def __init__(self,size,col):
        super().__init__(size)
        self.col=col
    def f_camera(self):
        print("Got the best Quality of fron camera")
    def get_details(self):
        print("Color =",self.col)
        self.get_det()
class Iphone_17(Iphone_16):
    def __init__(self, size, col,price):
        super().__init__(size, col)
        self.price=price   
    def storage(self):
        print("Increased storage !!")
    def get_DEtails(self):
        print(self.price,"Is the price")
        self.storage()
        print("--"*10)
        super().get_details()
o1=Iphone_17("18cm","gray",90000000)
o1.get_DEtails()
