from rdflib import Graph, URIRef
import tkinter as tk
from tkinter import ttk, messagebox
import math
g= Graph()
g.parse ('chemistry.owl',format='xml')
# ==========================
# CHEMISTRY TASK DEFINITIONS
# ==========================
CHEM_TASKS = {
    "Mass from Moles": {
        "formula": "mass = moles * molar_mass",
        "calc": lambda moles, molar_mass: moles * molar_mass,
        "inputs": ["moles", "molar_mass"],
        "example": {"moles": 2, "molar_mass": 18.015},
        "solution": 36.03,
        "hint": "Mass (g) = moles × molar mass"
    },

    "Moles from Mass": {
        "formula": "moles = mass / molar_mass",
        "calc": lambda mass, molar_mass: mass / molar_mass,
        "inputs": ["mass", "molar_mass"],
        "example": {"mass": 90, "molar_mass": 18.015},
        "solution": 4.996,
        "hint": "Moles = mass ÷ molar mass"
    },

    "Concentration (M)": {
        "formula": "M = moles / volume",
        "calc": lambda moles, volume: moles / volume,
        "inputs": ["moles", "volume"],
        "example": {"moles": 0.5, "volume": 0.25},
        "solution": 2.0,
        "hint": "Molarity (M) = moles ÷ volume (L)"
    }
}


# ==========================
# APPLICATION
# ==========================
class ChemITS:
    def __init__(self, root):
        self.root = root
        self.root.title("Chemistry ITS – Calculator")
        self.root.geometry("720x620")
        self.root.configure(bg="#e7f2ff")
        self.root.resizable(False, False)

        self.current_task = None
        self.entry_boxes = {}
        self.build_ui()

    # ==========================
    # UI BUILD
    # ==========================
    def build_ui(self):
        header = tk.Label(
            self.root,
            text="Chemistry Intelligent Tutoring System",
            font=("Helvetica", 20, "bold"),
            bg="#e7f2ff",
            fg="#003c70"
        )
        header.pack(pady=20)

        # Task selection
        frame = tk.Frame(self.root, bg="#e7f2ff")
        frame.pack(pady=5)

        tk.Label(frame, text="Choose a calculation:",
                 font=("Helvetica", 13), bg="#e7f2ff").pack(side="left")

        self.task_var = tk.StringVar()
        drop = ttk.Combobox(
            frame,
            textvariable=self.task_var,
            values=list(CHEM_TASKS.keys()),
            width=30,
            state="readonly"
        )
        drop.pack(side="left", padx=10)
        drop.bind("<<ComboboxSelected>>", self.load_task)

        # Info Frame
        self.info_frame = tk.LabelFrame(
            self.root,
            text="Formula & Hint",
            font=("Helvetica", 12, "bold"),
            bg="#d2e9ff",
            padx=10, pady=10
        )
        self.info_frame.pack(fill="x", padx=25, pady=15)

        self.formula_label = tk.Label(self.info_frame, bg="#d2e9ff", font=("Consolas", 12))
        self.formula_label.pack()

        self.hint_label = tk.Label(self.info_frame, bg="#d2e9ff",
                                   fg="#155a9e",
                                   font=("Helvetica", 10, "italic"))
        self.hint_label.pack()

        # Inputs
        self.input_frame = tk.LabelFrame(
            self.root,
            text="Enter Values",
            font=("Helvetica", 12, "bold"),
            padx=10, pady=10, bg="white"
        )
        self.input_frame.pack(fill="x", padx=25, pady=10)

        # Buttons
        btn_frame = tk.Frame(self.root, bg="#e7f2ff")
        btn_frame.pack(pady=15)

        tk.Button(btn_frame, text="Calculate",
                  command=self.calculate,
                  width=15, bg="#007acc", fg="white").pack(side="left", padx=8)

        tk.Button(btn_frame, text="Load Example",
                  command=self.load_example,
                  width=15, bg="#005fa3", fg="white").pack(side="left", padx=8)

        tk.Button(btn_frame, text="Reset",
                  command=self.reset,
                  width=12, bg="#cc3300", fg="white").pack(side="left", padx=8)

        # Result
        self.result_frame = tk.LabelFrame(
            self.root, text="Result",
            font=("Helvetica", 12, "bold"),
            bg="#d2e9ff", padx=10, pady=10
        )
        self.result_frame.pack(fill="x", padx=25, pady=10)

        self.result_label = tk.Label(
            self.result_frame,
            text="",
            font=("Helvetica", 18, "bold"),
            bg="#d2e9ff",
            fg="#003c70"
        )
        self.result_label.pack()

    # ==========================
    # LOAD TASK
    # ==========================
    def load_task(self, event=None):
        name = self.task_var.get()
        self.current_task = CHEM_TASKS[name]

        # Show formula & hint
        self.formula_label.config(text="Formula: " + self.current_task["formula"])
        self.hint_label.config(text="Hint: " + self.current_task["hint"])

        # Clear inputs
        for w in self.input_frame.winfo_children():
            w.destroy()
        self.entry_boxes.clear()

        # Create input boxes
        for param in self.current_task["inputs"]:
            row = tk.Frame(self.input_frame, bg="white")
            row.pack(fill="x", pady=3)

            tk.Label(row, text=param.capitalize()+":", bg="white",
                     font=("Helvetica", 11)).pack(side="left")

            e = tk.Entry(row, font=("Helvetica", 11), width=15)
            e.pack(side="right", padx=10)

            self.entry_boxes[param] = e

        self.result_label.config(text="")

    # ==========================
    # CALCULATE
    # ==========================
    def calculate(self):
        if not self.current_task:
            messagebox.showerror("Error", "Select a calculation first.")
            return

        try:
            values = [float(self.entry_boxes[k].get()) for k in self.current_task["inputs"]]
            result = self.current_task["calc"](*values)
            self.result_label.config(text=f"Result = {result:.4f}")

        except ValueError:
            messagebox.showerror("Error", "Please enter valid numbers.")
        except Exception as e:
            messagebox.showerror("Error", str(e))

    def load_example(self):
        if not self.current_task:
            return

        for key, val in self.current_task["example"].items():
            self.entry_boxes[key].delete(0, tk.END)
            self.entry_boxes[key].insert(0, str(val))

        messagebox.showinfo(
            "Example Loaded",
            f"Expected Answer: {self.current_task['solution']}"
        )

    # ==========================
    # RESET
    # ==========================
    def reset(self):
        self.task_var.set("")
        self.formula_label.config(text="")
        self.hint_label.config(text="")
        self.result_label.config(text="")

        for w in self.input_frame.winfo_children():
            w.destroy()
        self.entry_boxes.clear()
        self.current_task = None


# ==========================
# RUN
# ==========================
if __name__ == "__main__":
    root = tk.Tk()
    app = ChemITS(root)
    root.mainloop()
