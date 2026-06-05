
from tkinter import *
from tkinter import filedialog, messagebox
from PIL import Image, ImageTk,ImageEnhance
from filters import (
    grayscale_filter,
    blur_filter,
    edge_filter,
    sepia_filter
)
# Store image reference
original_img = None
filtered_img = None
photo = None
filtered_photo = None

def upload_image():
    global photo
    global original_img

    filepath = filedialog.askopenfilename(
        title="Select Image",
        filetypes=[("Image Files", "*.jpg *.jpeg *.png")]
    )

    if filepath:
        original_img = Image.open(filepath)

        display_img = original_img.copy()
        display_img.thumbnail((300, 380))

        photo = ImageTk.PhotoImage(display_img)

        original_label.config(image=photo, text="")
        original_label.image = photo

def apply_grayscale():
    global filtered_img
    global filtered_photo

    if original_img:

        filtered_img = grayscale_filter(original_img)

        display_img = filtered_img.copy()

        display_img.thumbnail((300, 380))

        filtered_photo = ImageTk.PhotoImage(display_img)

        filtered_label.config(image=filtered_photo, text="")
        filtered_label.image = filtered_photo
def apply_blur():
    global filtered_img
    global filtered_photo

    if original_img:

        filtered_img = blur_filter(original_img)

        display_img = filtered_img.copy()

        display_img.thumbnail((300, 380))

        filtered_photo = ImageTk.PhotoImage(display_img)

        filtered_label.config(image=filtered_photo, text="")

        filtered_label.image = filtered_photo
def apply_edge():
    print("Edge button clicked")

    global filtered_img
    global filtered_photo

    if original_img:

        filtered_img = edge_filter(original_img)

        display_img = filtered_img.copy()
        display_img = display_img.convert("RGB")

        display_img.thumbnail((300, 380))

        filtered_photo = ImageTk.PhotoImage(display_img)

        filtered_label.config(image=filtered_photo, text="")
        filtered_label.image = filtered_photo

def save_image():
    
    if filtered_img is None:

        messagebox.showwarning(
            "Warning",
            "Please apply a filter before saving."
        )

        return

    filepath = filedialog.asksaveasfilename(
        defaultextension=".jpg",
        filetypes=[
            ("JPEG Files", "*.jpg"),
            ("PNG Files", "*.png")
        ]
    )

    if filepath:

        try:
            filtered_img.save(filepath)

            messagebox.showinfo(
                "Success",
                "Image saved successfully!"
            )

        except Exception as e:

            messagebox.showerror(
                "Error",
                f"Failed to save image.\n{e}"
            )

def apply_sepia():
    
    print("Sepia button clicked")

    global filtered_img
    global filtered_photo

    if original_img:

        filtered_img = sepia_filter(original_img.copy())
        filtered_img.save("sepia_test.jpg")
        display_img = filtered_img.copy()
        display_img.thumbnail((300, 380))

        filtered_photo = ImageTk.PhotoImage(display_img)

        filtered_label.config(image=filtered_photo, text="")
        filtered_label.image = filtered_photo
def apply_brightness():
    
    global filtered_img
    global filtered_photo

    if original_img:

        enhancer = ImageEnhance.Brightness(
            original_img
        )

        filtered_img = enhancer.enhance(1.5)

        display_img = filtered_img.copy()

        display_img.thumbnail((300, 380))

        filtered_photo = ImageTk.PhotoImage(display_img)

        filtered_label.config(image=filtered_photo)

        filtered_label.image = filtered_photo
# Main Window
root = Tk()
root.title("Image Filter App")
root.geometry("1200x750")
root.configure(bg="white")

# Title
title = Label(
    root,
    text="IMAGE FILTER APP",
    font=("Arial", 32, "bold"),
    bg="white"
)
title.pack(pady=20)
button_frame = Frame(root, bg="white")
button_frame.pack(pady=10)


# Upload Button
upload_btn = Button(
    button_frame,
    text="Upload Image",
    font=("Arial", 12, "bold"),
    command=upload_image
)
upload_btn.grid(row=0, column=0, padx=10)

# Grayscale Button
gray_btn = Button(
    button_frame,
    text="Grayscale",
    font=("Arial", 12,"bold"),
    command=apply_grayscale
)
gray_btn.grid(row=0, column=1, padx=10)

# Blur Button
blur_btn = Button(
    button_frame,
    text="Blur",
    font=("Arial", 12,"bold"),
    command=apply_blur
)
blur_btn.grid(row=0, column=2, padx=10)

# Edge Detection Button
edge_btn = Button(
    button_frame,
    text="Edge Detection",
    font=("Arial", 12,"bold"),
    command=apply_edge
)
edge_btn.grid(row=0, column=3, padx=10)

save_btn = Button(
    button_frame,
    text="Save Image",
    font=("Arial", 12,"bold"),
    command=save_image
)
save_btn.grid(row=0, column=6, padx=10)

sepia_btn = Button(
    button_frame,
    text="Sepia",
    font=("Arial", 12, "bold"),
    command=apply_sepia
)
sepia_btn.grid(row=0, column=4, padx=10)
brightness_btn = Button(
    button_frame,
    text="Brightness",
    font=("Arial", 12, "bold"),
    command=apply_brightness
)
brightness_btn.grid(row=0, column=5, padx=10)


# Image Frame
image_frame = Frame(root, bg="white")
image_frame.pack(pady=20)

# Original Image Section
Label(
    image_frame,
    text="Original Image",
    font=("Arial", 16, "bold"),
    bg="white"
).grid(row=0, column=0, padx=50, pady=10)

original_label = Label(
    image_frame,
    bg="lightgray",
    bd=2,
    relief="solid"
)
original_label.grid(row=1, column=0, padx=50)

# Filtered Image Section
Label(
    image_frame,
    text="Filtered Image",
    font=("Arial", 16, "bold"),
    bg="white"
).grid(row=0, column=1, padx=50, pady=10)

filtered_label = Label(
    image_frame,
    bg="lightgray",
    bd=2,
    relief="solid"
)
filtered_label.grid(row=1, column=1, padx=50)

root.mainloop()