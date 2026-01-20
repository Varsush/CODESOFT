import customtkinter as ctk
import json
from tkinter import messagebox

# ---------------- Appearance ----------------
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

# ---------------- Load Contacts ----------------
try:
    with open("contacts.json", "r") as f:
        contacts = json.load(f)
except:
    contacts = {}

def save_contacts():
    with open("contacts.json", "w") as f:
        json.dump(contacts, f, indent=4)

# ---------------- App ----------------
app = ctk.CTk()
app.title("Contact Book")
app.geometry("900x700")
app.resizable(False, False)

# ---------------- State ----------------
selected_contact = None

# ---------------- Frames ----------------
left_frame = ctk.CTkFrame(app, width=260, corner_radius=20)
left_frame.pack(side="left", fill="y", padx=20, pady=20)

right_frame = ctk.CTkFrame(app, corner_radius=20)
right_frame.pack(side="right", fill="both", expand=True, padx=20, pady=20)

# ---------------- Title ----------------
ctk.CTkLabel(
    left_frame,
    text="📒 Contact Book",
    font=("Segoe UI", 22, "bold")
).pack(pady=20)

# ---------------- Contact List ----------------
contact_list = ctk.CTkTextbox(left_frame, height=260, corner_radius=15)
contact_list.pack(padx=20, pady=10, fill="both", expand=True)
contact_list.configure(state="disabled")

# ---------------- Input Fields ----------------
name_entry = ctk.CTkEntry(right_frame, placeholder_text="Name (for Add / Edit)")
phone_entry = ctk.CTkEntry(right_frame, placeholder_text="Phone Number")
email_entry = ctk.CTkEntry(right_frame, placeholder_text="Email Address")

name_entry.pack(pady=10, padx=40, fill="x")
phone_entry.pack(pady=10, padx=40, fill="x")
email_entry.pack(pady=10, padx=40, fill="x")

# ---------------- Output Area ----------------
output = ctk.CTkTextbox(right_frame, height=180, corner_radius=15)
output.pack(pady=20, padx=40, fill="both", expand=True)

def show_message(msg):
    output.delete("1.0", "end")
    output.insert("end", msg)

def clear_inputs():
    name_entry.delete(0, "end")
    phone_entry.delete(0, "end")
    email_entry.delete(0, "end")

# ---------------- Logic ----------------
def refresh_contact_list():
    contact_list.configure(state="normal")
    contact_list.delete("1.0", "end")
    for name in sorted(contacts):
        contact_list.insert("end", f"👤 {name}\n")
    contact_list.configure(state="disabled")

def add_contact():
    name = name_entry.get().strip()
    phone = phone_entry.get().strip()
    email = email_entry.get().strip()

    if not name or not phone:
        messagebox.showwarning("Warning", "Name and Phone are required")
        return

    contacts[name] = {"phone": phone, "email": email}
    save_contacts()
    refresh_contact_list()
    clear_inputs()
    show_message(f"✅ Contact added:\n\nName: {name}\n📞 {phone}\n✉️ {email}")

def view_all_contacts():
    if not contacts:
        show_message("📭 No contacts available")
        return

    output.delete("1.0", "end")
    output.insert("end", "📋 ALL CONTACTS\n\n")

    for name, data in contacts.items():
        output.insert(
            "end",
            f"👤 Name : {name}\n"
            f"📞 Phone: {data['phone']}\n"
            f"✉️ Email: {data['email']}\n"
            f"{'-'*30}\n"
        )

def select_contact(event):
    global selected_contact
    try:
        index = contact_list.index("@%s,%s" % (event.x, event.y))
        line = contact_list.get(index + " linestart", index + " lineend")
        name = line.replace("👤", "").strip()

        if name in contacts:
            selected_contact = name
            c = contacts[name]
            show_message(
                f"📌 Selected Contact\n\n"
                f"Name : {name}\n"
                f"📞 Phone: {c['phone']}\n"
                f"✉️ Email: {c['email']}"
            )
    except:
        pass

def load_for_edit():
    if not selected_contact:
        show_message("⚠️ Select a contact first")
        return

    c = contacts[selected_contact]
    clear_inputs()
    name_entry.insert(0, selected_contact)
    phone_entry.insert(0, c["phone"])
    email_entry.insert(0, c["email"])
    show_message("✏️ Editing mode enabled")

def update_contact():
    global selected_contact
    if not selected_contact:
        show_message("⚠️ Select a contact first")
        return

    new_name = name_entry.get().strip()
    phone = phone_entry.get().strip()
    email = email_entry.get().strip()

    if not new_name or not phone:
        show_message("❌ Name & Phone required")
        return

    del contacts[selected_contact]
    contacts[new_name] = {"phone": phone, "email": email}
    save_contacts()
    refresh_contact_list()
    selected_contact = new_name
    clear_inputs()
    show_message(f"✏️ Contact updated:\n\n{new_name}")

def delete_contact():
    global selected_contact

    if not selected_contact:
        show_message("⚠️ Select a contact to delete")
        return

    confirm = messagebox.askyesno(
        "Confirm Delete",
        f"Are you sure you want to delete '{selected_contact}'?"
    )

    if confirm:
        del contacts[selected_contact]
        save_contacts()
        refresh_contact_list()
        show_message("🗑️ Contact deleted successfully")
        selected_contact = None
    else:
        show_message("❎ Delete cancelled")

# ---------------- Bind ----------------
contact_list.bind("<Button-1>", select_contact)

# ---------------- Buttons ----------------
ctk.CTkButton(left_frame, text="➕ Add", command=add_contact).pack(pady=5, fill="x", padx=20)
ctk.CTkButton(left_frame, text="📋 View", command=view_all_contacts).pack(pady=5, fill="x", padx=20)
ctk.CTkButton(left_frame, text="✏️ Load to Edit", command=load_for_edit).pack(pady=5, fill="x", padx=20)
ctk.CTkButton(left_frame, text="💾 Update", command=update_contact).pack(pady=5, fill="x", padx=20)
ctk.CTkButton(left_frame, text="🗑️ Delete", command=delete_contact).pack(pady=5, fill="x", padx=20)

# ---------------- Init ----------------
refresh_contact_list()
app.mainloop()
