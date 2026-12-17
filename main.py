class Jarvis :
    def __init__(self):
        self.name = "Jarvis"
        self.version="1.001"

    def hey_Jarvis(self):
        print("Welcome , how can I help you ?")
    def model(self ):
        return (f"Model Name: {self.name} \n"f"Version : {self.version}")

    def listen(self   ):
        i=input("listening...")
        return(i.lower())
    def process_command(self):
        c=self.listen()
        if c=="hello" or c=="hey jarvis":
            return(self.hey_Jarvis())
        elif c=="open youtube":
            return("opening youtube ...")
        elif c=="open google":
            return("opening google...")
        else:
            return("sorry ! , I Can't do this right now...")
        
        

assistant=Jarvis()
print(assistant.process_command())

