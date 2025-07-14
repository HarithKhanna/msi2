# file=open('quotes.txt','w')
file=open('quotes.txt','a')
print("Keep entering Quotes. Type quit to break....")
quote= input('Enter a quote: ')

while quote != 'quit':
    file.write(quote)
    file.write('\n')
    print("Quote Saved....")
    quote=input("Enter a Quote: ")