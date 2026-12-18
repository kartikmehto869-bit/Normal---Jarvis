import sys
print(sys.executable)
class Jarvis :
    def __init__(self):
        self.name = "Jarvis"
        self.version="1.001"

    def hey_Jarvis(self):
        return("Welcome , how can I help you ?")
    def model(self ):
        return (f"Model Name: {self.name} \n"f"Version : {self.version}")

    def listen(self   ):
        from check2 import listen_voice 
        i=listen_voice()
        return(i.lower().strip(" "))
    
    def process_command(self):
       
        c=self.listen()
        if c=="hello" or c=="hey jarvis":
            return("hey jarvis")
        elif c=="open youtube":
            return("opening youtube ...")
        elif c=="open google":
            return("opening google...")
        else:
            return("sorry ! , I Can't do this right now...")
    def execution(self):
        import webbrowser
        import pyttsx3
        e=pyttsx3.init('sapi5')
        e.setProperty('rate', 145)
                
        command=self.process_command().strip(" ")
        if "opening youtube" in command:
            e.say("opening youtube...")
            e.runAndWait( )
            del e

            return(webbrowser.open("https://www.youtube.com"))
        elif "opening google" in command:
            e.say("opening google...")
            e.runAndWait()
            del e
            return(webbrowser.open("https://www.google.com"))
        elif  "hello" == command or "hey jarvis"== command:
            e.say("HEY how can i help you ... ")
            e.runAndWait()
            del e
            return(self.execution())
        else :
            e.say("sorry ! unable to perform this task ...")
            e.runAndWait()
            del e
            return(self.execution())
           
        




assistant=Jarvis()
assistant.execution()


