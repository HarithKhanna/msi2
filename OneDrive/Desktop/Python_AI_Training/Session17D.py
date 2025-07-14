# This file read/wrie operation will work only on flat files
# i.e. text files (e.g: .txt, .md, .py, .c, .cpp, .json etc etc)
# it won't work for docx, pdf, pptx
file = open('Session1.py','r')
# data = file.read()
lines=file.readlines()
print(len(lines))
# for line in lines:
#     print(line)

# Read the files from any path of your os location
file=open("",'r')
print(file.read())