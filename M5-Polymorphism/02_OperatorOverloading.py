#2.Operator Overloading
#Operators like + or * behave differently depending on the operand types. 
#You can also customize them for your own classes using dunder (magic) methods like __add__.


print("## Built-in behavior")
print("# '+' Operator Overloading")
print("1. Integer addition: ",10+20)
print("2. String concatnation: ","Py"+"thon")
print("3. Merging two differnt lists into one:",[10,20,30]+[40,50,60])

print("## Custom class behavior")
class Vector:
    def __init__(self,x,y):
        self.x=x
        self.y=y
    def __add__(self,other):
        return Vector(self.x+other.x,self.y+other.y)

v=Vector(2,3)
v1=Vector(4,5)
v2=v+v1
print("(v2.x,v2.y):",v2.x,v2.y) #6 8