class Jarvis :
    def __init__(self):
        self.name = "Jarvis"
        self.version="1.001"

    def hey_Jarvis(self):
        print("Welcome , how can I help you ")
    def model(self ):
        return (f"Model Name: {self.name} \n"f"Version : {self.version}")

    def listen(self   ):
        i=input("listening...")
        return(i.lower())
        

assistant=Jarvis()
print(assistant.listen())
