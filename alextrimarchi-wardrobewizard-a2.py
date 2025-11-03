# for JSON closet attributes (Kelsey Makes Things, 2022)
# importing all the software i need - json file for photos and TK-inter for
import json
import os
import random
from PIL import Image, ImageTk
import tkinter as tk
from tkinter import ttk, messagebox

#(CodePal.ai, n.d.) and (Kelsey Makes Things, 2022) - used a combination of these two tutorials
# naming closet file so it is easy to open when TK-inter is needed
WARDROBE = "test-closet.json"
IMAGES = "images"


# telling my code what my outfit needs to contain - all outfits need a top, bottom and shoes
class Outfit:
    def __init__(self, policy, closet):
        self.policy = policy
        self.order = ["top", "bottom", "shoe"]
        self.piece_type_to_list = {
            "top": closet["tops"],
            "bottom": closet["bottoms"],
            "shoe": closet["shoes"]
        }

    # randomises outfit - ensures that outfit is new everytime
    def generate(self):
        self._randomise_piece_lists()
        outfit = self._get_valid_outfit()
        return outfit


    def _randomise_piece_lists(self):
        for piece_type, lst in self.piece_type_to_list.items():
            self.piece_type_to_list[piece_type] = random.sample(lst, len(lst))

    # checks if the outfit matches the rules
    def _get_valid_outfit(self):
        outfit = {}
        for piece_type in self.order:
            for piece in self.piece_type_to_list[piece_type]:
                outfit[piece_type] = piece
                if self.policy.is_valid(**outfit):
                    break
            else:
                raise Exception(f"Cannot generate outfit: no valid {piece_type} found.")
        return outfit


# Outfit criteria - making sure the user gets shown an outfit that matches what they want and that clothing matches the rules and attributes selected
class OutfitPolicy:
    def __init__(self, Casual=False, Going_Out=False, Hot=False, Cold=False, closet=None):
        self.Casual_required = Casual
        self.Going_Out_required = Going_Out
        self.Hot_required = Hot
        self.Cold_required = Cold
        self.piece_type_to_list = {
            "top": closet["tops"],
            "bottom": closet["bottoms"],
            "shoe": closet["shoes"]
        }

    def is_valid(self, top=None, bottom=None, shoe=None):
        pieces = {"top": top, "bottom": bottom, "shoe": shoe}
        for piece_type, piece in pieces.items():
            if piece is None:
                continue
            attr = piece["attributes"]
            if self.Casual_required and not attr.get("Casual", False):
                return False
            if self.Going_Out_required and not attr.get("Going Out", False):
                return False
            if self.Hot_required and not attr.get("Hot", False):
                return False
            if self.Cold_required and not attr.get("Cold", False):
                return False
        return True



def main():
    # Load closet JSON
    with open(WARDROBE, "r") as f:
        closet = json.load(f)

    # Tkinter window (GeeksforGeeks, 2025)
    root = tk.Tk()
    root.title("Wardrobe Wizard - Outfit Generator")
    root.geometry("2560x1600")
    root.configure(bg="#D8B4E2")

    # Labels - creates label, size, colour and space between other labels (GeeksforGeeks, 2025)
    tk.Label(root, text="Welcome to Wardrobe Wizard, Your Very Own Outfit Generator",
             font=("Comic Sans MS", 24, "bold"), bg="#D8B4E2").pack(pady=10)
    tk.Label(root, text="Select Your Outfit Style:", font=("Comic Sans MS", 20), bg="#D8B4E2").pack(pady=20)

    # Dropdown menu - style (TutorialsPoint, 2023)
    style_var = tk.StringVar(value="Click Here")
    style_menu = ttk.Combobox(root, textvariable=style_var, values=["Casual", "Going Out"], state="readonly")
    style_menu.pack()

    # label for weather conditions, font, size, colour, space between other labels (GeeksforGeeks, 2025)
    tk.Label(root, text="Select Weather Condition:", font=("Comic Sans MS", 20), bg="#D8B4E2").pack(pady=25)
    weather_var = tk.StringVar(value="Click Here")

    # Dropdown menu - weather (TutorialsPoint, 2023)
    weather_menu = ttk.Combobox(root, textvariable=weather_var, values=["Hot", "Cold"], state="readonly")
    weather_menu.pack()

    # label - before results are shown (GeeksforGeeks, 2025)
    result_label = tk.Label(root, text="Get Ready to See Your Outfit and Watch the Magic Happen", font=("Arial", 25))
    result_label.pack(pady=15)

    # how i want the images to be displayed - eg size, gap between photos  (GeeksforGeeks2025)
    image_frame = tk.Frame(root, bg="#D8B4E2")
    image_frame.pack()

    def display_outfit_images(filenames):
        # clear previous images
        for widget in image_frame.winfo_children():
            widget.destroy()
        image_refs = []

#Layout of images
        for filename in filenames:
            img_path = os.path.join(IMAGES, filename)
            img = Image.open(img_path).resize((150, 150))
            img_tk = ImageTk.PhotoImage(img)
            lbl = tk.Label(image_frame, image=img_tk, bg="#D8B4E2")
            lbl.image = img_tk
            lbl.pack(side="left", padx=20)
            image_refs.append(img_tk)

    # Generate outfit button (GeeksforGeeks, 2025)
    def generate_outfit():
        try:
            policy = OutfitPolicy(
                Casual=(style_var.get() == "Casual"),
                Going_Out=(style_var.get() == "Going Out"),
                Hot=(weather_var.get() == "Hot"),
                Cold=(weather_var.get() == "Cold"),
                closet=closet
            )

            # displays the outfit names all together  (GeeksforGeeks, 2025)
            outfit = Outfit(policy, closet).generate()
            names = ", ".join([outfit[p]["name"] for p in ["top", "bottom", "shoe"]])

            # label that shows final outfit (Tutorials Point, 2023)
            result_label.config(text=f"Your Outfit Today: {names}")
            display_outfit_images([outfit[p]["filename"] for p in ["top", "bottom", "shoe"]])
        except Exception as e:
            messagebox.showerror("Error", str(e))


    # generate outfit button (PythonGUIs, 2025)
    tk.Button(root, text="Generate Outfit", command=generate_outfit,
              font=("Comic Sans MS", 25), bg="#05000a", fg="black").pack(pady=20)

    root.mainloop()

#needed to run the program (RealPython, 2024)
if __name__ == "__main__":
    main()
