import os
import cv2
import matplotlib.pyplot as plt
import numpy as np
from tkinter import *   
import tkinter as tk  
from tkinter import ttk  
import glob
from tkinter import filedialog
from gtts import gTTS
from playsound import playsound
#from mpyg321.MPyg123Player import MPyg123Player # or MPyg321Player if you installed mpg321

def browseFiles():
    filename2 = filedialog.askopenfilename(initialdir = "d:/PythonSignLanguage",
                                          title = "Select a File",
                                          filetypes = (("all files",
                                                        "*.txt*"),
                                                       ("all files",
                                                        "*.*")))
      
    # Change label contents
 
  

    img = cv2.imread(filename2)
    
    #cv2.imshow("Input image",img)
    
    def InitiateCNN(img):
        if len(img.shape) == 2:
            plt.imshow(img, cmap='gray')
            plt.show()
        else:
            plt.imshow(cv2.cvtColor(img, cv2.COLOR_BGR2RGB))
            plt.show()

    source=filename2
    img = cv2.imread(source)

    cv2.imshow("Input image",img)
    gray_img = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    binary_img = cv2.adaptiveThreshold(gray_img, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
                                   cv2.THRESH_BINARY_INV, 131, 15)
    #InitiateCNN(binary_img)

    """
    im = binary_img
    ret, thresh = cv2.threshold(im, 150, 255, cv2.THRESH_BINARY)
    kernel = np.ones((5, 5), np.uint8)
    opening = cv2.morphologyEx(thresh, cv2.MORPH_OPEN, kernel)
    cleaned = morphology.remove_small_objects(opening, min_size=62, connectivity=2)
    #cv2.imshow("cleaned", cleaned)
    binary_img=cleaned
    """
    got=""
    found=0
    img1=cv2.imread(source)
    # Convert it to HSV
    folder='dataset'
    for filename in os.listdir(folder):
        img2 = cv2.imread(os.path.join(folder,filename))
        #cv2.imshow("Input image",img2)
        #print(filename)
        if img2 is not None:
            img1_hsv = cv2.cvtColor(img1, cv2.COLOR_BGR2HSV)
            img2_hsv = cv2.cvtColor(img2, cv2.COLOR_BGR2HSV)

# Calculate the histogram and normalize it
        hist_img1 = cv2.calcHist([img1_hsv], [0,1], None, [180,256], [0,180,0,256])
        cv2.normalize(hist_img1, hist_img1, alpha=0, beta=1, norm_type=cv2.NORM_MINMAX);
        hist_img2 = cv2.calcHist([img2_hsv], [0,1], None, [180,256], [0,180,0,256])
        cv2.normalize(hist_img2, hist_img2, alpha=0, beta=1, norm_type=cv2.NORM_MINMAX);

# find the metric value
        metric_val = cv2.compareHist(hist_img1, hist_img2, cv2.HISTCMP_BHATTACHARYYA)
        if metric_val == 0.0:
            print(" ")
            got=filename
            #cv2.imshow("Fresh Fruit",img1)
            found=found+1
#print("\n")
    _, _, boxes, _ = cv2.connectedComponentsWithStats(binary_img)
    # first box is the background
    boxes = boxes[1:]
    filtered_boxes = []
    rot=0
    for x,y,w,h,pixels in boxes:
        if pixels < 10000 and h < 200 and w < 200 and h > 10 and w > 10:
            filtered_boxes.append((x,y,w,h))
            rot+=1

    for x,y,w,h in filtered_boxes:
        cv2.rectangle(img, (x,y), (x+w,y+h), (0,0,255),2)


    if found==0:
        T.insert(tk.END,"Could Not Recognize")
    else:
        got = got.split(" ")[0]	
        got="Sign: "+got+"\n"
        print(got)
        got=got.replace(".png"," ")
        got=got.replace(".jpg"," ")
        T.insert(tk.END,got)


        #player = MPyg123Player()
        language = 'en'
        # Passing the text and language to the engine,          # here we have marked slow=False. Which tells          # the module that the converted audio should 
        # have a high speed
        myobj = gTTS(text=got, lang=language, slow=False)
        # Saving the converted audio in a mp3 file named         # welcome 
        myobj.save("./welcome.mp3")
        playsound("./welcome.mp3")
        #player.play_song("./welcome.mp3")  
        # Playing the converted file
        #os.system("mpg321 welcome.mp3")



root = Tk()

# specify size of window.
root.geometry("500x500")
root.config(background = "white")
# Create text widget and specify size.
T = Text(root, height = 20, width = 52,background="black", foreground="yellow")
# Create label
l = Label(root, text = "SIGN DETECTION PORTAL")
l.config(font =("Courier", 18))



# Create button for next text.
b1 = Button(root, text = "Browse Image", command = browseFiles)


# Create an Exit button.
b2 = Button(root, text = "Exit",
			command = root.destroy)


l.pack()
T.pack()
b1.pack()
b2.pack()




tk.mainloop()

'''
def InitiateCNN(img):
    if len(img.shape) == 2:
        plt.imshow(img, cmap='gray')
        plt.show()
    else:
        plt.imshow(cv2.cvtColor(img, cv2.COLOR_BGR2RGB))
        plt.show()

source="Sample_Inputs/1.jpg"
img = cv2.imread(source)

cv2.imshow("Input image",img)
gray_img = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
binary_img = cv2.adaptiveThreshold(gray_img, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
                                   cv2.THRESH_BINARY_INV, 131, 15)
#InitiateCNN(binary_img)

"""
im = binary_img
ret, thresh = cv2.threshold(im, 150, 255, cv2.THRESH_BINARY)
kernel = np.ones((5, 5), np.uint8)
opening = cv2.morphologyEx(thresh, cv2.MORPH_OPEN, kernel)
cleaned = morphology.remove_small_objects(opening, min_size=62, connectivity=2)
#cv2.imshow("cleaned", cleaned)
binary_img=cleaned
"""

found=0
img1=cv2.imread(source)
# Convert it to HSV
folder='dataset'
for filename in os.listdir(folder):
    img2 = cv2.imread(os.path.join(folder,filename))
	#if img2 is not None:
    img1_hsv = cv2.cvtColor(img1, cv2.COLOR_BGR2HSV)
    img2_hsv = cv2.cvtColor(img2, cv2.COLOR_BGR2HSV)

# Calculate the histogram and normalize it
    hist_img1 = cv2.calcHist([img1_hsv], [0,1], None, [180,256], [0,180,0,256])
    cv2.normalize(hist_img1, hist_img1, alpha=0, beta=1, norm_type=cv2.NORM_MINMAX);
    hist_img2 = cv2.calcHist([img2_hsv], [0,1], None, [180,256], [0,180,0,256])
    cv2.normalize(hist_img2, hist_img2, alpha=0, beta=1, norm_type=cv2.NORM_MINMAX);

# find the metric value
    metric_val = cv2.compareHist(hist_img1, hist_img2, cv2.HISTCMP_BHATTACHARYYA)
    if metric_val == 0.0:
        print("Fresh Fruit")
        cv2.imshow("Fresh Fruit",img1)
        found=found+1
#print("\n")
_, _, boxes, _ = cv2.connectedComponentsWithStats(binary_img)
# first box is the background
boxes = boxes[1:]
filtered_boxes = []
rot=0
for x,y,w,h,pixels in boxes:
    if pixels < 10000 and h < 200 and w < 200 and h > 10 and w > 10:
        filtered_boxes.append((x,y,w,h))
        rot+=1

for x,y,w,h in filtered_boxes:
    cv2.rectangle(img, (x,y), (x+w,y+h), (0,0,255),2)


if found==0:
    print("Unknown Person")    
'''
