# a built in data type that store set of values  
#for list we use[] these brackets and seperated by comma
#marks=[23,45,75,33.5,36,87,99]#first index of list is zero
#print(marks)#agar hum marks sa pehla (len)use kara ga tu list ki length batai ga
#print(marks[5])#agar hum marks sa pehla (type) use kara ga tu datatype batai ga
#print(marks[0])

#student=["karan","delhi",67.6,56]
#print(student)
#print(student[3])
#student=student[1:3]
#student=student[3:1]

#fruits=["apple","mango","cherry","banana","pear"]
#print(fruits[3])#(-1 means last item)
#print(fruits[-1])#(-2 means 2 last item)
#print(fruits[0:2])
#print(fruits[-2])
#fruits.append("kiwi")
#print(len(fruits))

#list=[1,2,4,9,5,46]
#list.append(7)
#print(len(list))
#print(list.remove(1))
#print(list) 
#list.sort() #ascending  
#print("list"(list.sort()))

#print(list)
#print(list.sort(reverse=True))#descending
#print ( list.reverse())
#print(list)
#print(list.pop(4))#particular index item remove karna
#print(list)    


#fruit1 =input("enter first fruit")
#fruit2 =input("enter second fruit")
#fruit3 =input("enter third fruits")
#fruits=[fruit1,fruit2,fruit3]
#print("list:",fruits)
#print(f"list:{fruits[0]}|last:{fruits[-1]}")

#num1=int(input("enter1 number"))
#num2=int(input("enter second number"))
#num3=int(input("enter third number"))
#num4=int(input("enter fourth number"))
#numbers=[num1,num2,num3,num4]
#print("list",numbers)
#total =sum(numbers)
#avg=round(total/4,2)
#largest=max(numbers)
#smallest=min(numbers)
#print(f"sum:{total}|avg:{avg}")
#print(f"largest:{largest}|smallest:{smallest}")



#colors=["red","blue","green"]
#new_color=input("enter new color:")
#colors.append(new_color)
#colors.insert(0,"black")
##colors.remove("green")
#print("list",colors)
#print("length",len(colors))
##colors.sort()
#print("sorted",colors)


#mark1=int(input("enter marks"))
#marks2=int(input("enter marks"))
#marks3=int(input("enter marks"))
#marks=[mark1,marks2,marks3]
#print("list",marks)
#total=sum(marks)[]
#percentage=((total/300)*100)
#largest=max(marks)
#smallest=min(marks)
##print(f"largest{largest}|smallest{smallest}")

#guest=["ali","sara","zain"]
#new_guest=input("enter new guest")
#guest.append(new_guest)
#guest.insert(1,"hina")
#guest.remove("zain")
#print("list",guest)
#guest.sort()
#print("sorted",guest)

#price1=float(input("enter price"))
#price2=float(input("enter price"))
#price3=float(input("enter price"))
#prices=[price1,price2,price3]
#print("print",prices)
#total_bill=sum(prices)
#print("price",total_bill)
#avg=(sum(prices)/len(prices),2)
#print("avg",avg)
#cheap_item=min(prices)
#highest_item=max(prices)
#print(f"price{highest_item}|price{cheap_item}")

fruits=["apple","banana"]
fruits.append("mango")
print("print",fruits)
fruits.insert(1,"kiwi")
print("fruits",fruits)
fruits.remove("banana")
print("print",fruits)
print(len(fruits))

fruits.pop()
fruits.sort()
print("g",fruits)
fruits.insert(3,"blue berry")
print("y",fruits)
fruits.insert(3,"graphs")
print("j",fruits)
fruits.reverse()
fruits.index("apple")
print("k",fruits)
print("list",fruits)

mark1=int(input("enter number"))
mark2=int(input("enter number"))
marks=[mark1,mark2]
sum=mark1+mark2
print("marks",sum)
avg=sum/2
print("avg",avg)
largest=max(marks)
print("larger",largest)
smallest=min(marks)
print("smaller",smallest)