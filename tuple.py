 #create immutable(not change) sequence of data type
tup=(6,9,4,3,7,8)
#tup={0}
print(tup.count(3))#means jo value likhi ha kitnib dafa a rahi ha
print(tup.index(4))#means jo value likhi ha 4 parA wo kis index pa ha

mark1=int(input("enter number"))
mark2=int(input("enter number"))
marks=(mark1,mark2)
sum=mark1+mark2
print("marks",sum)
avg=sum/2
print("avg",avg)
largest=max(marks)
print("larger",largest)
smallest=min(marks)
print("smaller",smallest)