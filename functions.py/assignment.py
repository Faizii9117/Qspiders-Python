#area of rectangular prism
pie=3.14
def rect_prism(lw,lh,wh):
    area=2*lw+lh+wh
    print(area)

#area of cone
def area_cone(r):
    area=pie*r*r+1
    print(area)

#area of cylender
def area_cylinder(r,h):
    area=2*pie*r*h+2*pie*r*r
    print(area)

#area of sphere
def area_sphere(r):
    area=4*pie*r*r
    print(area)

#area of kite
def area_kite(d1,d2):
    area=0.5*d1*d2
    print(area)

#area of polygon
def area_polygon(p,a):
    area=0.5*p*a
    print(area)
