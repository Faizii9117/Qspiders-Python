'''
* It is a phenominon of writting the data into the file or reading the data from 
  the file
* File is a container which is used to store the data
* Before going with file handling in python open function used to get assebility
  of file 
SYNTAX:- 
var=("file.exe/location","mode") 
* Mode is a operation further we classify it in three types
1. write mode
2. read mode
3. append mode

1.Write mode
* It is representated with "W"
* It is used to write the data in the file in this case the file is not present it is 
going to create a file and writes the data
* If the file is already present then it overrides the previous data by new data  
* It can be performed in two ways
1. writeof
by using write function it is possible to write a single line of data in the form 
of a string
SYNTAX:- var.writeof(data)
2.writelines
by using writeline function it is possible to write multiple lines of data in the
form of a list
SYNTAX:- var.writelines(data)

*Once after operation is done the opened file should be closed using close function

'''
a=open("file.txt","w")

# a.write("Today is independence day")
# a.write("\n79th independence day")
# a.close()
l=["there is no holiday on sunday","python is completed","if you cant change the girl"
"change the girl","war2 is best"]

for i in l:
    a.write("\n")
    a.writelines(i)

a.close()

'''
2. READ MODE
It is used to read the data and file
* If the file is not present it is going to raise an error
* For this read method we have three functions classified
1.Read()
2.Readline() 
3.Readlines()

1.Read()
By using read function it is possible to get entire data from the file 
and this data should be stored in a variable
SYNTAX:-  new_var=var.read()

2.readline()
Using readline it is possible to read the data line by line

3.Readlines()
It is possible to read the complete data in the form of lists

'''
a=open("file.txt","r")
print(a.read())
a.close()
# there is no holiday on sunday
# python is completed
# if you cant change the girlchange the girl
# war2 is best


a=open("file.txt","r")
print(a.readline())
print(a.readline())
print(a.readline())
print(a.readline())
a.close()


a=open("file.txt","r")
print(a.readlines())
# ['\n', 'there is no holiday on sunday\n', 'python is completed\n', 'if you cant change the girlchange the girl\n', 'war2 is best']
a.close()



# sample=open("C:\Users\Sk Nabeel\OneDrive\Desktop\sample.txt.txt","r")
# print(sample.read())
# sample.close()
# SyntaxError: (unicode error) 'unicodeescape' codec can't decode bytes in position 2-3: truncated \UXXXXXXXX escape
sample=open("C:\\Users\\Sk Nabeel\\OneDrive\\Desktop\\sample.txt.txt","r")
print(sample.read())
sample.close()


'''
3.APPEND MODE
* It works exactly same like write method
* It will not override the data
* we have to methods in append the append method
'''
l=["hello","wdihsajashxuhdasxuDJSXHUdw","dsdygasxbmxgygdsMBBXVXlzxx",""
"DWIagdsbdSDXKSBXMzxBNXBbzMXzXz","DWDGWysdHSdxiuI y uA","VDxvzygysABXZXBiyasBdsAS"
"asDSAcccvzxc"]
for i in l:
    a.writelines(i)
    a.write('\n')

a.close()