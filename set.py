#color ={"red","blue","green"}
#color.add("yellow")#add only add one number
#color.remove("green")#if  any number which are not written in rlist and you written in remove create error
#color.update(["yellow","silver"])#add more than one value
#color.discard("golden")# not exit in discard but the error not generate
#color.pop()
#print(color)# koi ek element remove hoga but not confirm kon sa remove hog

n1=int(input("enter 1 number"))
n2=int(input("enter 2 number"))
n3=int(input("enter 3 number"))
n4=int(input("enter 4 number"))
n5=int(input("enter 5 number"))
unique={n1,n2,n3,n4,n5}
print("h",unique)
unique_count=len(unique)
print("j",unique_count)
duplicate_count=5-unique_count
print("k",duplicate_count)
