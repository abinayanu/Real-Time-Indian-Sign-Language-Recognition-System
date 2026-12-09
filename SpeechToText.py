import tkinter as tk
from tkinter import Label, Text
from PIL import Image, ImageTk
import speech_recognition as sr
import os

def listen_and_recognize():
    recognizer = sr.Recognizer()
    print('Recognizer object created...')
    with sr.Microphone() as source:
        status_label.config(text="Listening...")
        try: 
            print(source)
            audio = recognizer.listen(source, timeout=10)
            print(audio)
            recognized_text = recognizer.recognize_google(audio)
            text_box.delete(1.0, tk.END)
            text_box.insert(tk.END, recognized_text)
            display_image_for_keyword(recognized_text)
        except sr.UnknownValueError:
            status_label.config(text="Could not understand audio.")
        except sr.RequestError:
            status_label.config(text="Speech recognition service error.")
        except Exception as e:
            status_label.config(text=f"Error: {str(e)}")

def display_image_for_keyword(text):
    keywords = ["sorry", "please", "thank","thankyou","angry","eating","welcome","happy"]
    matched_keyword = None
    for keyword in keywords:
        if keyword.lower() in text.lower():
            matched_keyword = keyword.lower()
            break

    if matched_keyword:
        image_path = os.path.join("dataset", f"{matched_keyword.lower()} .jpg")
        status_label.config(text=image_path)
        if os.path.exists(image_path):
            load_image(image_path)
        else:
            status_label.config(text=f"Image not found for '{matched_keyword}'.")
    else:
        status_label.config(text="No matching keyword found.")

def load_image(image_path):
    img = Image.open(image_path)
    img = img.resize((200, 200))  # Resize the image to fit the GUI
    img_tk = ImageTk.PhotoImage(img)
    image_label.config(image=img_tk)
    image_label.image = img_tk

# Initialize the Tkinter window
root = tk.Tk()
root.title("Speech to Text with Image Display")
root.geometry("400x500")

# Create a text box to display the recognized text
text_box = Text(root, height=5, width=40)
text_box.pack(pady=10)

# Create a label to display the status
status_label = Label(root, text="Click 'Listen' to start.")
status_label.pack(pady=10)

# Create a label to display the image
image_label = Label(root)
image_label.pack(pady=10)

# Create a button to start listening
listen_button = tk.Button(root, text="Listen", command=listen_and_recognize)
listen_button.pack(pady=10)

# Run the Tkinter event loop
root.mainloop()
