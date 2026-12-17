name=[]
marks=[]
subject=[]
name=input("enter your name:")
marks=input("enter your marks:")
subject=input("enter your subject:")
print(name, marks, subject)


cost=12
pens=5
print("total price of 5 pens:",cost*pens)


age= int(input("enter your age:"))
if age>=18:
   print("can vote")
else:
   print(" cannot vote")


time=130
hours=130//60
min=130%60
print("full hours are:",hours)
print("remaining minutes are:",min)


marks=60
attendance=80
if marks>=35 and attendance>=75:
    print("eligible")
else:
    print("not eligible")


num= int(input("enter a number:"))
if num>0:
   print("positive")
elif num<0:
    print("negative")
else:
    print("zero")
  
