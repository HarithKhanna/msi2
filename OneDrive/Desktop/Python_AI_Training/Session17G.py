from Session17F import Visitors

visitor=Visitors()
visitor.add_visitor()
print(visitor.to_csv())

file=open("visitors.csv",'a')
file.write(visitor.to_csv())