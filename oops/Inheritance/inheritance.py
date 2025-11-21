class sample:
    def sam(self):
        print("sam function from sample class")
class Mainclass(sample):
    def main(self):
        print("main fun from Main class")

o1=Mainclass()
o1.main()
o1.sam()