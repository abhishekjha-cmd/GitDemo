class student:
    subject = "Hindi","English"
    marks = 98,99


    @staticmethod
    def __init__():
        print("Hey Abhishek ")
     
    def getinfo(self):
        print(f"The subject is {self.subject},and the marks are {self.marks}.")

    @staticmethod 
    def greet():
        print("Hello Student")


abhishek=student
abhishek.__init__()
abhishek.greet()
student.getinfo(abhishek)
# abhishek.getinfo()

