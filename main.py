class student: 
    school="Juja st peters"
    grade=8
    print("i am in grade", grade)
    print("i school at", school)
    
object1=student()
object2=student()
print("i am in grade", object1)
class student:
    school="Juja st Peters"
    def introduction(self):
        print("hi i am a student at", self.school)
    def details(self):
        print("hello i am i grade", self.grade)
Tamara=student()   
Tamara.grade=int(input("Enter grade:"))
Tamara.introduction()
Tamara.details()
        
    

       