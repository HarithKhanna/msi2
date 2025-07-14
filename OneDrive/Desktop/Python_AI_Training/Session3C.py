#To visualize and code whatsapp chat as dictionary and list of dictionary
WA_chat={
    'Name' : 'Ansh M TIET A25',
    'Phone no.' : '+91 96504 90690',
    'About' : 'Happy :)',
    'Disappearing Messages' : 'Off',
    'Chat' : [
        {
            'Sender' : 'Harith',
            'Date' : '18/06/25',
            'Time' : '21:51',
            'Message' : 'Naa :) :)'
        },
        {
            'Sender' : 'Ansh',
            'Date' : '18/06/25',
            'Time' : '21:50',
            'Message' : 'Tu college me hai?'
        },
        {
            'Sender' : 'Ansh',
            'Date' : '11/06/25',
            'Time' : '12:15',
            'Message' : ':('
        },
        {
            'Sender' : 'Harith',
            'Date' : '11/06/25',
            'Time' : '12:14',
            'Message' : '728-730'
        },
        {
            'Sender' : 'Ansh',
            'Date' : '11/06/25',
            'Time' : '12:14',
            'Message' : 'Rooms kya h'
        },
        {
            'Sender' : 'Harith',
            'Date' : '11/06/25',
            'Time' : '12:13',
            'Message' : 'Yeh nhi lega'
        },
        {
            'Sender' : 'Harith',
            'Date' : '11/06/25',
            'Time' : '12:11',
            'Message' : 'Harshit Abhishek'
        },
    ]
}

print(WA_chat,type(WA_chat),id(WA_chat))
print()

print(WA_chat['Chat'],type(WA_chat['Chat']),id(WA_chat['Chat']))
print()

print(WA_chat['Chat'][0])
print()

print(WA_chat['Chat'][3])
print()
