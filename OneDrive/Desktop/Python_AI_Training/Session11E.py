from Session11C import Message
from Session11D import Message_list

message1=Message(
                    text= "Hello",
                    sender="Ron",
                    receiver="Ted",
                    status="Seen"
                )

message2=Message(
                    text= "How are you?",
                    sender="Ron",
                    receiver="Ted",
                    status="Seen"
                )

message3=Message(
                    text= "Hii, I am good",
                    sender="Ted",
                    receiver="Ron",
                    status="Seen"
                )

message4=Message(
                    text= "Are you in the city?",
                    sender="Ron",
                    receiver="Ted",
                    status="Delivered"
                )



whatsapp_list=Message_list()
whatsapp_list.add(message=message1)
whatsapp_list.add(message=message2)
whatsapp_list.add(message=message3)
whatsapp_list.add(message=message4)

print(vars(whatsapp_list))
whatsapp_list.iterate()
whatsapp_list.iterate(direction=-1)