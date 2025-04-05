import tkinter as tk
from tkinter import filedialog, messagebox
from PIL import Image, ImageTk
import cv2
import pytesseract
from gtts import gTTS
import os
import threading
from playsound import playsound

# Set Tesseract path if it's not in your system PATH
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

def speak(text):
    try:
        tts = gTTS(text=text, lang='en')
        tts.save("instruction.mp3")
        playsound("instruction.mp3")
        os.remove("instruction.mp3")
    except Exception as e:
        messagebox.showerror("TTS Error", str(e))

def process_text_and_speak(img):
    try:
        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        text = pytesseract.image_to_string(gray)
        print("[TEXT DETECTED]:", text.strip())

        if text.strip():
            speak(text)
        else:
            speak("No readable text found.")
    except Exception as e:
        messagebox.showerror("Processing Error", str(e))

def recognize_from_webcam():
    cap = cv2.VideoCapture(0)
    if not cap.isOpened():
        messagebox.showerror("Webcam Error", "Could not open webcam.")
        return

    messagebox.showinfo("Instructions", "Press 's' to scan text. Press 'q' to quit webcam.")

    while True:
        ret, frame = cap.read()
        if not ret:
            continue

        cv2.imshow("Webcam - Press 's' to scan", frame)
        key = cv2.waitKey(1) & 0xFF

        if key == ord('s'):
            process_text_and_speak(frame)
        elif key == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()

def recognize_from_file():
    file_path = filedialog.askopenfilename(filetypes=[("Image Files", "*.png *.jpg *.jpeg")])
    if file_path:
        try:
            img = cv2.imread(file_path)
            if img is not None:
                process_text_and_speak(img)
            else:
                messagebox.showerror("Error", "Failed to load the image.")
        except Exception as e:
            messagebox.showerror("File Error", str(e))

def threaded(func):
    return lambda: threading.Thread(target=func).start()

# GUI Setup
root = tk.Tk()
root.title("Text Recognition App")
root.geometry("400x300")
root.configure(bg="#f0f0f0")

header = tk.Label(root, text="Text Recognition & Speech", font=("Helvetica", 16), bg="#f0f0f0")
header.pack(pady=30)

file_btn = tk.Button(root, text="Choose Image from PC", font=("Arial", 12), command=threaded(recognize_from_file), bg="#2196f3", fg="white", padx=10, pady=5)
file_btn.pack(pady=10)

webcam_btn = tk.Button(root, text="Use Webcam", font=("Arial", 12), command=threaded(recognize_from_webcam), bg="#4caf50", fg="white", padx=10, pady=5)
webcam_btn.pack(pady=10)

def welcome_instruction():
    speak("Welcome. To choose the image from images or use webcam, please tap the appropriate button.")

root.after(1000, lambda: threading.Thread(target=welcome_instruction).start())

root.mainloop()
