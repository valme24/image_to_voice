import cv2
import pytesseract
import tkinter as tk
from tkinter import filedialog
from PIL import Image, ImageTk
import threading
import pyttsx3
import queue
import time

# Set Tesseract path
pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'

# -------------------- Voice Engine with Queue --------------------
tts_queue = queue.Queue()
engine = pyttsx3.init()
engine.setProperty('rate', 160)  # Faster speech rate

def tts_worker():
    while True:
        text = tts_queue.get()
        if text:
            try:
                engine.say(text)
                engine.runAndWait()
            except RuntimeError:
                pass
        tts_queue.task_done()

# Start TTS thread
threading.Thread(target=tts_worker, daemon=True).start()

def speak(text):
    tts_queue.put(text)

# -------------------- OCR Logic --------------------
def extract_text_from_image(image):
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    text = pytesseract.image_to_string(gray)
    return text.strip()

def handle_image(image):
    text = extract_text_from_image(image)
    if text:
        speak("Text detected is: " + text)
    else:
        speak("No readable text found in the image.")

# -------------------- Actions --------------------
def choose_image():
    speak("Please select an image from your computer.")
    file_path = filedialog.askopenfilename(filetypes=[("Image files", "*.jpg *.jpeg *.png")])
    if file_path:
        image = cv2.imread(file_path)
        handle_image(image)

def capture_from_webcam():
    speak("Webcam is open. Press S to scan text, or Q to quit.")
    cap = cv2.VideoCapture(0)

    if not cap.isOpened():
        speak("Unable to open webcam.")
        return

    while True:
        ret, frame = cap.read()
        if not ret:
            speak("Failed to capture image.")
            break

        # Show webcam frame
        cv2.imshow("Webcam - Press 's' to Scan or 'q' to Quit", frame)
        key = cv2.waitKey(1) & 0xFF

        if key == ord('s'):
            cv2.destroyAllWindows()
            handle_image(frame)
            break
        elif key == ord('q'):
            speak("Webcam closed.")
            break

    cap.release()
    cv2.destroyAllWindows()

# -------------------- GUI --------------------
def main_gui():
    window = tk.Tk()
    window.title("Image Text Reader")
    window.geometry("400x300")
    window.configure(bg="#f0f0f0")

    label = tk.Label(window, text="Text Recognition App", font=("Helvetica", 16, "bold"), bg="#f0f0f0")
    label.pack(pady=20)

    btn1 = tk.Button(window, text="Choose Image", font=("Helvetica", 14), width=20,
                     command=lambda: threading.Thread(target=choose_image).start())
    btn1.pack(pady=10)

    btn2 = tk.Button(window, text="Use Webcam", font=("Helvetica", 14), width=20,
                     command=lambda: threading.Thread(target=capture_from_webcam).start())
    btn2.pack(pady=10)

    speak("Welcome to the image text reader app. Please choose to upload an image or use the webcam.")
    window.mainloop()

# -------------------- Start App --------------------
if __name__ == "__main__":
    main_gui()
