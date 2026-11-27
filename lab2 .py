fruits=["Apple","banana","cherry","mango","orange"]
print("first fruit(index0):",fruits[0])
print("third fruit(index3):",fruits[3])
#2
student_marks={
"fatima":88,
"aliza":68,
"meerab":45,
"fariha":47,
"hadia":88,
"noor":33,
"zain":44,
"kashaf":67,
"jack": 57,
"charlie":66,
}
print("student marks Dictionary")
print(student_marks)
#3

set_a ={"red","blue","yellow","purple"}
set_b ={"yellow","purple","green","pink"}
intersection_result=set_a & set_b
union_result =set_a |set_b
print("set A:",set_a)
print("set B:",set_b)
print("set A:",set_a)
print("set B:",set_b)
print("intersection(AND):",intersection_result)
print("union:",union_result)
#4

students = {
    "S01":"Alice",
    "S02":"Bob"
}
students["S03"]= "Charlie"
print("updated students dictionary:")
print(students)
#5

students_list=[
    {"name":"bilal","age":21,"grade":"A+"}
]
new_student={"name":"chaman","age":22,"grade":"B"}

print("updated student List:")
for student in students_list:
 print(student)   







