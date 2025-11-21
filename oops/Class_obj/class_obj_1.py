# class sample:
#     def demo(self):
#         print(id(self))
#         print("hello demo function from sample")
#     def m1(self):
#         self.demo
#         print(id(self))

# s1=sample()
# print(id(s1)) #2441135160544
# print(id(sample)) #2441134160032
# print(id(s1.demo)) #2441135338624
# print(id(s1.m1)) #2441135338624
# print("--"*10)
# s2=sample()
# print(id(s2)) #2441135160592
# print(id(sample)) #2441134160032
# print(id(s2.demo)) #2441135338624
# print(id(s2.m1)) #2441135338624

# print(s1.demo)
# s1.demo()
# s1.m1()
# # print(type(sample))\\


# class student:
#     def stdinfo(self,name,id,age):
#         print(name,id,age)

# s=student()
# s.stdinfo("faisal","fai@123",21)
# print("--"*100)
# s1=student()
# s1.stdinfo("raju","raju@123",22)

# class boys():
#     def details(self,name ,city,id):
#         print(name,city,id)
        


# d1=boys()
# d1.details("raju","hyderabad",123)
# d1.details("sonu","hyderabad",456)
# d1.details("sai","hyderabad",678)
# print(type(boys))


class employee:
    def details(self,name,id1,sal):
        print(name,id1,sal)

e1=employee("faisu","fai@123",50000)
print(e1.name,e1.id1,e1.sal)
print("--"*10)
e2=employee("raju","raju@123",60000)
print(e1.name,e2.id1,e2.sal)