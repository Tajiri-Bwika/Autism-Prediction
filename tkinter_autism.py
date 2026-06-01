import tkinter as tk
from tkinter import ttk, messagebox
import pandas as pd
import joblib
import os
import hashlib

# Secure Load pipeline 
MODEL_PATH = "autism_pipeline.joblib"
EXPECTED_SHA256 = "ca6a97469b10c4cc5b81a5a57bbc25f494308800c72d092dcf7957120c008de5"

def verify_file_sha256(path, expected_hash):
    if not os.path.exists(path):
        raise FileNotFoundError(f"Model file not found: {path}")

    with open(path, "rb") as file:
        actual_hash = hashlib.sha256(file.read()).hexdigest()

    if actual_hash != expected_hash:
        raise ValueError(
            "Model file verification failed. "
            "The model file may have been changed. "
            "For safety, the app will not load it."
        )

verify_file_sha256(MODEL_PATH, EXPECTED_SHA256)

model = joblib.load(MODEL_PATH)

# ── AQ-10 Questions ────────────────────────────────────────────────────────────
AQ_QUESTIONS = [
    ("A1",  "I often notice small sounds when others do not."),
    ("A2",  "I usually concentrate more on the whole picture, rather than small details."),
    ("A3",  "I find it easy to do more than one thing at once."),
    ("A4",  "If there is an interruption, I can switch back quickly to what I was doing."),
    ("A5",  "I find it easy to read between the lines when someone talks to me."),
    ("A6",  "I know how to tell if someone listening to me is getting bored."),
    ("A7",  "When reading a story, I find it difficult to work out the characters' intentions."),
    ("A8",  "I like to collect information about categories of things such as cars or birds."),
    ("A9",  "I find it easy to work out what someone is thinking or feeling just by looking."),
    ("A10", "I find it difficult to work out what other people are intending to do."),
]

ETHNICITIES = [
    "Asian", "White-European", "Latino", "Black", "Middle Eastern ",
    "South Asian", "Hispanic", "Pasifika", "Turkish", "Others", "others",
]

COUNTRIES = [
    "Malaysia", "United States", "United Kingdom", "Australia", "India",
    "Brazil", "Canada", "New Zealand", "China", "Germany", "France",
    "Pakistan", "Bangladesh", "South Africa", "Others",
]

RELATIONS = ["Self", "Parent", "Health care professional", "Relative", "Others"]

# ── Main window ────────────────────────────────────────────────────────────────
root = tk.Tk()
root.title("Autism Screening Tool")
root.configure(bg="#f0f0f0")
root.resizable(True, True)

# ── Scrollable canvas ──────────────────────────────────────────────────────────
main_canvas = tk.Canvas(root, bg="#f0f0f0", highlightthickness=0)
v_scroll = tk.Scrollbar(root, orient="vertical", command=main_canvas.yview)
main_canvas.configure(yscrollcommand=v_scroll.set)

v_scroll.pack(side="right", fill="y")
main_canvas.pack(side="left", fill="both", expand=True)

frame = tk.Frame(main_canvas, bg="#f0f0f0", padx=30, pady=20)
win_id = main_canvas.create_window((0, 0), window=frame, anchor="nw")

def on_frame_configure(e):
    main_canvas.configure(scrollregion=main_canvas.bbox("all"))

def on_canvas_configure(e):
    main_canvas.itemconfig(win_id, width=e.width)

frame.bind("<Configure>", on_frame_configure)
main_canvas.bind("<Configure>", on_canvas_configure)

# Mouse-wheel scroll
def _on_mousewheel(event):
    main_canvas.yview_scroll(int(-1 * (event.delta / 120)), "units")
root.bind_all("<MouseWheel>", _on_mousewheel)

# ── Title ──────────────────────────────────────────────────────────────────────
tk.Label(
    frame, text="ASD Screening Predictor",
    font=("Arial", 22, "bold"), bg="#f0f0f0"
).grid(row=0, column=0, columnspan=3, pady=(10, 2))

tk.Label(
    frame,
    text="Answer A1–A10 (No=0, Yes=1).  Then click Predict.",
    font=("Arial", 11), bg="#f0f0f0", fg="#444"
).grid(row=1, column=0, columnspan=3, pady=(0, 14))

# ── AQ Question rows ───────────────────────────────────────────────────────────
aq_vars = {}   # code -> IntVar  (0=No, 1=Yes)

header_font = ("Arial", 10, "bold")
q_font      = ("Arial", 10)

tk.Label(frame, text="Question", font=header_font, bg="#f0f0f0", anchor="w"
         ).grid(row=2, column=0, sticky="w", pady=2)
tk.Label(frame, text="No (0)", font=header_font, bg="#f0f0f0"
         ).grid(row=2, column=1, padx=(20, 5))
tk.Label(frame, text="Yes (1)", font=header_font, bg="#f0f0f0"
         ).grid(row=2, column=2, padx=(5, 20))

ttk.Separator(frame, orient="horizontal").grid(
    row=3, column=0, columnspan=3, sticky="ew", pady=4
)

for i, (code, question) in enumerate(AQ_QUESTIONS):
    row = 4 + i
    var = tk.IntVar(value=0)
    aq_vars[code] = var

    tk.Label(
        frame,
        text=f"{code}: {question}",
        font=q_font, bg="#f0f0f0", anchor="w", wraplength=520, justify="left"
    ).grid(row=row, column=0, sticky="w", pady=3)

    tk.Radiobutton(frame, variable=var, value=0,
                   bg="#f0f0f0").grid(row=row, column=1, padx=(20, 5))
    tk.Radiobutton(frame, variable=var, value=1,
                   bg="#f0f0f0").grid(row=row, column=2, padx=(5, 20))

ttk.Separator(frame, orient="horizontal").grid(
    row=14, column=0, columnspan=3, sticky="ew", pady=10
)

# ── Demographic fields ─────────────────────────────────────────────────────────
LABEL_W = 14
demo_row = 15

def demo_label(text, row):
    tk.Label(frame, text=text, font=("Arial", 10, "bold"),
             bg="#f0f0f0", width=LABEL_W, anchor="e"
             ).grid(row=row, column=0, sticky="e", pady=5)

# Age
demo_label("AGE:", demo_row)
age_var = tk.StringVar(value="21")
tk.Entry(frame, textvariable=age_var, width=18, font=("Arial", 10)
         ).grid(row=demo_row, column=1, columnspan=2, sticky="w", pady=5)

# Gender
demo_label("GENDER:", demo_row + 1)
gender_var = tk.StringVar(value="Male")
ttk.Combobox(
    frame, textvariable=gender_var,
    values=["Male", "Female"], state="readonly", width=16, font=("Arial", 10)
).grid(row=demo_row + 1, column=1, columnspan=2, sticky="w", pady=5)

# Ethnicity
demo_label("ETHNICITY:", demo_row + 2)
eth_var = tk.StringVar(value="Asian")
ttk.Combobox(
    frame, textvariable=eth_var,
    values=ETHNICITIES, state="readonly", width=22, font=("Arial", 10)
).grid(row=demo_row + 2, column=1, columnspan=2, sticky="w", pady=5)

# Jaundice at birth
demo_label("JAUNDICE:", demo_row + 3)
jaundice_var = tk.StringVar(value="No")
ttk.Combobox(
    frame, textvariable=jaundice_var,
    values=["No", "Yes"], state="readonly", width=16, font=("Arial", 10)
).grid(row=demo_row + 3, column=1, columnspan=2, sticky="w", pady=5)

# Family autism
demo_label("FAMILY ASD:", demo_row + 4)
fam_var = tk.StringVar(value="No")
ttk.Combobox(
    frame, textvariable=fam_var,
    values=["No", "Yes"], state="readonly", width=16, font=("Arial", 10)
).grid(row=demo_row + 4, column=1, columnspan=2, sticky="w", pady=5)

# Country
demo_label("COUNTRY:", demo_row + 5)
country_var = tk.StringVar(value="Malaysia")
ttk.Combobox(
    frame, textvariable=country_var,
    values=COUNTRIES, state="readonly", width=22, font=("Arial", 10)
).grid(row=demo_row + 5, column=1, columnspan=2, sticky="w", pady=5)

# Used app before
demo_label("USED APP:", demo_row + 6)
app_var = tk.StringVar(value="No")
ttk.Combobox(
    frame, textvariable=app_var,
    values=["No", "Yes"], state="readonly", width=16, font=("Arial", 10)
).grid(row=demo_row + 6, column=1, columnspan=2, sticky="w", pady=5)

# Relation
demo_label("RELATION:", demo_row + 7)
rel_var = tk.StringVar(value="Self")
ttk.Combobox(
    frame, textvariable=rel_var,
    values=RELATIONS, state="readonly", width=22, font=("Arial", 10)
).grid(row=demo_row + 7, column=1, columnspan=2, sticky="w", pady=5)

ttk.Separator(frame, orient="horizontal").grid(
    row=demo_row + 8, column=0, columnspan=3, sticky="ew", pady=12
)

# ── Result label ───────────────────────────────────────────────────────────────
result_row = demo_row + 9
result_label = tk.Label(
    frame, text="Result: (none)",
    font=("Arial", 16, "bold"), bg="#f0f0f0"
)
result_label.grid(row=result_row, column=0, columnspan=3, pady=(0, 12))

# ── Predict & Clear ────────────────────────────────────────────────────────────
def predict():
    # Validate age
    try:
        age_val = int(age_var.get())
    except ValueError:
        messagebox.showerror("Input Error", "Please enter a valid integer for Age.")
        return

    # Build input row
    scores = {f"{code}_Score": aq_vars[code].get() for code in aq_vars}
    result_score = sum(scores.values())

    gender_map = {"Male": "m", "Female": "f"}
    yn_map = {"Yes": "yes", "No": "no"}

    row = {
        **scores,
        "age":             age_val,
        "gender":          gender_map[gender_var.get()],
        "ethnicity":       eth_var.get(),
        "jundice":         yn_map[jaundice_var.get()],
        "austim":          yn_map[fam_var.get()],
        "contry_of_res":   country_var.get(),
        "used_app_before": yn_map[app_var.get()],
        "result":          result_score,
        "age_desc":        "18 and more",
        "relation":        rel_var.get(),
    }

    df = pd.DataFrame([row])
    pred = model.predict(df)[0]
    prob = model.predict_proba(df)[0][1] * 100

    if pred == 1:
        result_label.config(
            text=f"Result: Autism Traits Likely  ({prob:.0f}% confidence)",
            fg="#cc0000"
        )
    else:
        result_label.config(
            text=f"Result: Autism Traits Unlikely  ({100 - prob:.0f}% confidence)",
            fg="#007700"
        )


def clear_form():
    for var in aq_vars.values():
        var.set(0)
    age_var.set("21")
    gender_var.set("Male")
    eth_var.set("Asian")
    jaundice_var.set("No")
    fam_var.set("No")
    country_var.set("Malaysia")
    app_var.set("No")
    rel_var.set("Self")
    result_label.config(text="Result: (none)", fg="black")


btn_frame = tk.Frame(frame, bg="#f0f0f0")
btn_frame.grid(row=result_row + 1, column=0, columnspan=3, pady=10)

tk.Button(
    btn_frame, text="Predict", font=("Arial", 12), width=14,
    bg="#4a90d9", fg="white", relief="flat", command=predict
).pack(side="left", padx=20)

tk.Button(
    btn_frame, text="Clear", font=("Arial", 12), width=14,
    bg="#888", fg="white", relief="flat", command=clear_form
).pack(side="left", padx=20)

# ── Window size & launch ───────────────────────────────────────────────────────
root.geometry("760x700")
root.update_idletasks()
root.mainloop()