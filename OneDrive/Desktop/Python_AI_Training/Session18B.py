# Utility class, where we will have file IO operations
# IO -> Input (reading data from file into program)
#    -> Output (writing data into file from program)

import os # operating system

# Controller using OOPS
class FIle_Helper:

    def __init__(self):
        
        sportsmen_file_path='Sportsmen_list.csv'

        if os.path.exists(sportsmen_file_path):
            print("File_Helper Initialized")
        else:
            file=open('Sportsmen_list.csv','a')
            headers='serial_no, name, sport, country, league_team, popularity_index, networth, date_time_stamp\n'
            file.write(headers)
            print("File_Helper Initialized for the first time.")

    def write_in_file(self,content):
        file=open('Sportsmen_list.csv','a')
        file.write(content)
        print('Content: ',content,'saved in file')

    def read_file(self):
        file=open('Sportsmen_list.csv','r')
        lines=file.readlines()
        print("Reading data from file. Total lines: ",len(lines))
        
        for line in lines:
            print(line)

    def file_size(self):
        file=open('Sportsmen_list.csv','r')
        data=file.read()
        return len(data)
    
    def lines_in_file(self):
        file=open('Sportsmen_list.csv','r')
        lines=file.readlines()
        return len(lines)
