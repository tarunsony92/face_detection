import os
import pickle
import face_recognition
import tkinter as tk
from tkinter import filedialog, messagebox

ENCODING_PATH = "data/gril_team_face_encodings.pkl"


def generate_and_store_embedding(image_path, person_name):
    if not os.path.exists(image_path):
        raise FileNotFoundError("Image not found")

    image = face_recognition.load_image_file(image_path)

    face_locations = face_recognition.face_locations(image)
    if len(face_locations) == 0:
        raise ValueError("No face detected in image")
    if len(face_locations) > 1:
        raise ValueError("Multiple faces detected")

    encoding = face_recognition.face_encodings(image, face_locations)[0]

    if os.path.exists(ENCODING_PATH) and os.path.getsize(ENCODING_PATH) > 0:
        with open(ENCODING_PATH, "rb") as f:
            data = pickle.load(f)
    else:
        data = {"encodings": [], "names": []}

    if person_name in data["names"]:
        raise ValueError("This name already exists")

    data["encodings"].append(encoding)
    data["names"].append(person_name)

    os.makedirs(os.path.dirname(ENCODING_PATH), exist_ok=True)

    with open(ENCODING_PATH, "wb") as f:
        pickle.dump(data, f)


# -------------------- TKINTER UI --------------------

def browse_image():
    file_path = filedialog.askopenfilename(
        filetypes=[("Image Files", "*.jpg *.jpeg *.png")]
    )
    image_path_var.set(file_path)


def submit():
    name = name_entry.get().strip()
    image_path = image_path_var.get()

    if not name or not image_path:
        messagebox.showerror("Error", "Name and image are required")
        return

    try:
        generate_and_store_embedding(image_path, name)
        messagebox.showinfo("Success", f"Face added for {name}")
        name_entry.delete(0, tk.END)
        image_path_var.set("")
    except Exception as e:
        messagebox.showerror("Error", str(e))


# -------------------- MAIN WINDOW --------------------

root = tk.Tk()
root.title("Face Embedding Generator")
root.geometry("400x250")

tk.Label(root, text="Enter Name").pack(pady=5)
name_entry = tk.Entry(root, width=40)
name_entry.pack()

tk.Label(root, text="Select Image").pack(pady=5)

image_path_var = tk.StringVar()
tk.Entry(root, textvariable=image_path_var, width=40).pack()

tk.Button(root, text="Browse", command=browse_image).pack(pady=5)
tk.Button(root, text="Save Face", command=submit).pack(pady=15)

root.mainloop()
