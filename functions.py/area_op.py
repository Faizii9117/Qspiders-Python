def area_circle(radius):
    pie=3.14
    area=pie*radius*radius
    print(area)

def area_square(side):
    area=side*side
    print(area,"is the area of square")

def area_rect(length,width):
    area=length*width
    print(area,"is the area of rectangle")

def area_triangle(base,height):
    area=1/2*base*height
    print(area,"is the area of triangle")


def area_trapezoid(base,base_1,height):
    area=1/2*base*base_1*height
    print(area,"is the area of trapezoid")

def area_ellipse(radius,radius_1):
    pie=3.14
    area=pie*radius*radius_1
    print(area,"is the area of Ellipse")


while True:
    print("welcome :) ")
    print("Enter 1 to perform area of circle")
    print("Enter 2 to perform area of square")
    print("Enter 3 to perform area of rectangle")
    print("Enter 4 to perform area of triangle")
    print("Enter 5 to perform area of trapezoid")
    print("Enter 6 to perform area of Ellipse")
    no=int(input("Enter the number"))

    if (no==1):
        rad=int(input("Enter the Radius"))
        area_circle(rad)
    elif(no==2):
        sd=int(input("Enter the side"))
        area_square(sd)
    elif(no==3):
        ln=int(input("Enter the Length"))
        wd=int(input("Enter the width"))
        area_rect(ln,wd)
    elif(no==4):
        bs=int(input("Enter the base"))
        ht=int(input("Enter the height"))
        area_triangle(bs,ht)
    elif(no==5):
        b=int(input("Enter the Base"))
        b1=int(input("Enter the Base_1"))
        h=int(input("Enter the height"))
        area_trapezoid(b,b1,h)
    elif(no==6):
        radi=int(input("Enter the Radius"))
        radii=int(input("Enter the radius_1"))
        area_ellipse(radi,radii)

    else:
        print("Invalid input !!")
    
    no=int(input("Enter one to repeate two to terminate "))
    if(no==1):
        continue
    else:
        break

print("thank u :) ")




