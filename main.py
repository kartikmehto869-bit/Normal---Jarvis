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

    def listen(self):
        
               
        from check2 import listen_voice 
        i=listen_voice()
        return(i.lower().strip(" "))
    
    def process_command(self):
       
        c=self.listen()
        if c=="hello" or c in ['jarvis' , 'javis', 'hey javis','hey jarvis','service','hey service','hello jarvis']:
            return("hey jarvis")
        elif c=="open youtube":
            return("opening youtube ...")
        elif c=="open google":
            return("opening google...")
        elif c=="play a song":
            return("song")
        elif c=='':
            return "did'nt hear that"
        elif c=='internet error':
            return("connection failed")
        elif c=="who are you":
            return("intro")
        else:
            import soundcorrection as s 
            
            return (s.text_correction(c))
            

    
    def Intro(self):
        import pyttsx3
        e=pyttsx3.init('sapi5')
        e.setProperty('rate', 145)
        e.say(f" JARVIS VERSION {self.version} ")
        e.runAndWait()
   
    
    def execution(self):
        import webbrowser
        import pyttsx3
        e=pyttsx3.init('sapi5')
        e.setProperty('rate', 145)
                   
        command=(self.process_command()).strip(" ")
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
        elif "intro"==command:
            e.say(f"I am KM Jarvis version {self.version} my developer is KARTIK")
            e.runAndWait()
            del e
            return(self.execution())
        elif "song"==command:
            song={"Guzaarish":"https://www.youtube.com/watch?v=CEbB9kdu8ng",
            "Barsaat":"https://www.youtube.com/watch?v=Lp1KuI4E1xk&list=RDLp1KuI4E1xk&start_radio=1","shape of you": "https://www.youtube.com/watch?v=JGwWNGJdvx8",
            "blinding lights": "https://www.youtube.com/watch?v=4NRXx6U8ABQ",
            "kesariya": "https://www.youtube.com/watch?v=BddP6PYo2gs",
            "chaleya": "https://www.youtube.com/watch?v=VAdGW7QDJiU"}
            
            import random
            a=list(song.values())
            
            e.say("playing a song for you...")
            e.runAndWait()
            del e
            webbrowser.open(random.choice(a))
        elif "connection failed"==command:
            e.say("internet error , try after some time ...")
            e.runAndWait()
            del e
        elif "did'nt hear that"==command:
            e.say("sorry , try to ask again... ")
            e.runAndWait()
            del e
            return(self.execution())
        
        else :
            import ai_handle as  A
            e.say(A.ask_jarvis(command))
            e.runAndWait()
            del e
            return(self.execution())

            
            
           
        




assistant=Jarvis()
assistant.Intro()
assistant.execution()


