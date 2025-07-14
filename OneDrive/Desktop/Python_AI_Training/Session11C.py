"""
    Create a doubly Linked list for a whatsapp chat with a memory diagram
    
    Class1: WhatsappMessage: text, sender, receiver, status
    Class2: WhatsappMessageList: head, tail,size

"""

class Message:

    def __init__(self, text='NA', sender='NA', receiver='NA', status="NA"):

        self.text=text
        self.sender=sender
        self.receiver=receiver
        self.status=status
        self.next=None
        self.prev=None

    def show(self):

        print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
        print("Text: ",self.text)
        print("Sender: ",self.sender)
        print("Receiver: ",self.receiver)
        print("Status: ",self.status)
        print("--------------------------------")

