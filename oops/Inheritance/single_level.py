# class sample:
#     def sam(self):
#         print("sam function from sample class")
# class Mainclass(sample):
#     def main(self):
#         print("main fun from Main class")

# o1=Mainclass()
# o1.main()
# o1.sam()


class laptop:
    def get_details(self):
        print("get_details function")
        return self.name
        # return self.col
        # return self.price

class details(laptop):
    def fun(self):
        print("detailed function is inhereted class of laptop")
    
o1=details("lenove","black",927222)
o1.get_details()