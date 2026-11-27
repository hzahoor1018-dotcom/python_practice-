name=(input("enter name:"))
roll_no=int(input("rnter roll_no"))
marks=int(input("enter marks"))
student={"name":name,"roll_no":roll_no,"marks":marks}
print("dictionary",student)
print("name",name)
print("rollno",roll_no)
print("marks",marks)

contacts={"bilal":"03214647457","sara":"03214647489"}
new_number=int(input("new number")) 
new_name=input("new name")
contacts[new_name]=new_number
search=input("search a name")
print("result:"contacts.get(search,"not found"))
