import cv2
import pytesseract
from gtts import gTTS
from playsound import playsound
import os
import time
from tkinter import *
from tkinter import filedialog, messagebox, scrolledtext

# Set the Tesseract path (change if installed elsewhere)
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

def preprocess_image(img):
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    gray = cv2.threshold(gray, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)[1]
    gray = cv2.medianBlur(gray, 3)
    return gray

def speak_text(text):
    if text.strip():
        filename = f"output_{int(time.time())}.mp3"
        tts = gTTS(text=text, lang='en', slow=False)
        tts.save(filename)
        playsound(filename)
        os.remove(filename)
    else:
        messagebox.showinfo("Info", "No readable text found.")

def extract_text_and_speak(img):
    processed = preprocess_image(img)
    text = pytesseract.image_to_string(processed)
    output_textbox.delete(1.0, END)
    output_textbox.insert(END, text.strip())
    speak_text(text)

def use_webcam():
    cap = cv2.VideoCapture(0)
    if not cap.isOpened():
        messagebox.showerror("Error", "Webcam not accessible.")
        return

    messagebox.showinfo("Instructions", "Press 's' to scan and 'q' to quit webcam window.")
    while True:
        ret, frame = cap.read()
        if not ret:
            break
        cv2.imshow("Webcam - Press 's' to scan, 'q' to quit", frame)
        key = cv2.waitKey(1) & 0xFF
        if key == ord('s'):
            extract_text_and_speak(frame)
        elif key == ord('q'):
            break
    cap.release()
    cv2.destroyAllWindows()

def upload_image():
    file_path = filedialog.askopenfilename(filetypes=[("Image Files", "*.png *.jpg *.jpeg *.bmp")])
    if not file_path:
        return
    img = cv2.imread(file_path)
    if img is None:
        messagebox.showerror("Error", "Failed to load image.")
        return
    extract_text_and_speak(img)

# ---------- GUI Setup ----------
root = Tk()
root.title("Text-to-Speech from Image or Webcam")
root.geometry("600x500")
root.config(bg="#f0f0f0")

Label(root, text="Text Recognition & Speech", font=("Helvetica", 18, "bold"), bg="#f0f0f0").pack(pady=10)

Button(root, text="📷 Use Webcam", font=("Helvetica", 14), command=use_webcam, bg="#d1e7dd", width=20).pack(pady=10)
Button(root, text="📁 Upload Image", font=("Helvetica", 14), command=upload_image, bg="#cfe2ff", width=20).pack(pady=10)

Label(root, text="Extracted Text:", font=("Helvetica", 12, "bold"), bg="#f0f0f0").pack(pady=10)
output_textbox = scrolledtext.ScrolledText(root, wrap=WORD, width=60, height=10, font=("Helvetica", 10))
output_textbox.pack(padx=10, pady=10)

root.mainloop()
