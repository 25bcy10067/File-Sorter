import subprocess
import tkinter as tk
from tkinter import filedialog
from os import chdir

class App:
    dname = ""
    def fopen(self):
        self.dname = filedialog.askdirectory(parent=self.root, title = "Select the folder you wan to sort") # opens the os popup for folder selector
        self.folder.config(text = self.dname) # Updates the path displayed in main window
        chdir(self.dname) # move terminal to sorting dir

    def sorter(self):
        def get_list():
            file_list = subprocess.run(["ls"], capture_output=True, text=True).stdout # runs ls in shell
            file_list = file_list.split('\n') # the output was a paragraph string so i made it in list so i can iterate through items and not characters.
            file_list.remove("") # removes "" which is the last element in list
            print(file_list, type(file_list))
            return file_list
        files = get_list()
        extensions = {"doc" : ['.pdf', '.txt', '.odt', '.ppt', '.zip', '.tar.gz'], "audio" : ['.mp3', '.wav'], "video" : ['.mp4', '.mov'], 'image' : ['.png', '.jpg', '.jpeg']} # extension database
        sorted = {"Documents" : [], "Music" : [], "Videos" : [], 'Pictures' : []} # categorising file based on extension
        for file in files:
            extVal = file.find('.') # checks if has a . in name of file
            if extVal == -1: continue # if no . then it consider it as folder and move to next iteration
            extension = file[extVal:].lower() # get extension from name
            # checks extension category and puts it accordingly
            if extension in extensions["audio"] : sorted["Music"].append(file) 
            elif extension in extensions["video"] : sorted["Videos"].append(file)
            elif extension in extensions["image"] : sorted["Pictures"].append(file)
            else: sorted['Documents'].append(file) # all docs and non database extensiona are put in doc folder
        
        # Check if folder exits
        def mk_fold(data):
            # folders = {'Documents' : "", 'Pictures' : '', 'Music': '', 'Videos' : ''}
            folders = ['Documents', 'Pictures', 'Music', 'Videos']
            for folder in folders:
                if folder not in data: subprocess.run(['mkdir', folder]) # Create category folder if doesnot exits
        
        mk_fold(files)

        for category in sorted: # category = key of sorted
            for file in sorted[category]:  # file = file in a category of sorted
                subprocess.run(['mv', file, category+'/'+file]) # move files to respective folders

        tk.Label(self.root, text="Success", font = 'Arial 14').pack() # shows success just for looking good and process till here is done
 

    def __init__(self, root):
        self.root = root # create a self.root attribute for root window to assign with instance name
        self.root.geometry("900x600") # main window geometry
        self.root.title("Hi") # main window title
        self.folder = tk.Label(self.root, text = self.dname, font = "Arial 14") # folder path display
        self.folder.pack()
        foldbut = tk.Button(self.root, text="Select Folder", font= "Arial 14", command=self.fopen) # select folder button
        foldbut.pack()
        sort = tk.Button(self.root, text = "Sort", font = "Arial 14", command=self.sorter) #  sort button
        sort.pack()



root = tk.Tk() # creates root window
app = App(root) # create App instance and root window is passed in it
root.mainloop()