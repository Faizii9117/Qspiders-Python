import time
def facebook(main):
    def inner(*args,**kwargs):
        # delay=time.sleep(5)
        starttime=time.time()
        print("start time=",starttime)
        print("Login task")
        main(*args,*kwargs)
        print("logout task")
        endtime=time.time()
        print("Ending time=",endtime)
        print("execution time is =",endtime-starttime)
    return inner
    
@facebook
def a():
    print("upload post")

@facebook
def b():
    print("share")

@facebook
def c():
     print("watching stories")



a()


def add(a,b):
    return a+b

add=add(-10,-20)
rev=abs(add)
print(rev)

# if (add>=0):
#     print("+ve")
# else:
#     print("-ve")
