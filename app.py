import tkinter as tk
from tkinter import messagebox
import json
import sys
import os

# Get the directory of the exe / script
def get_base_dir():
    if getattr(sys, 'frozen', False):
        return os.path.dirname(sys.executable)
    return os.path.dirname(os.path.abspath(__file__))

def set_icon(root):
    icon_path = os.path.join(get_base_dir(), "icon.ico")
    if os.path.exists(icon_path):
        try:
            root.iconbitmap(icon_path)
        except Exception:
            pass

def load_items():
    path = os.path.join(get_base_dir(), "items.json")
    if not os.path.exists(path):
        messagebox.showerror("Error", f"Could not find items.json at:\n{path}")
        return []
    try:
        with open(path, "r", encoding="utf-8") as f:
            data = json.load(f)
        if not isinstance(data, list):
            raise ValueError("JSON must be a list")
        return data
    except Exception as e:
        messagebox.showerror("Error", f"Failed to read items.json:\n{e}")
        return []

class ClipboardApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Clipboard Manager")
        self.root.geometry("420x520")
        self.root.minsize(320, 300)
        self.root.configure(bg="#1e1e2e")
        self.root.resizable(True, True)

        # Override close button to minimize instead of quit
        self.root.protocol("WM_DELETE_WINDOW", self.minimize_app)

        self.build_ui()

    def build_ui(self):
        # Title bar area
        title_frame = tk.Frame(self.root, bg="#181825", pady=10)
        title_frame.pack(fill="x")

        tk.Label(
            title_frame,
            text="📋  Clipboard Manager",
            font=("Segoe UI", 13, "bold"),
            bg="#181825",
            fg="#cdd6f4"
        ).pack()

        # Scrollable button area
        container = tk.Frame(self.root, bg="#1e1e2e")
        container.pack(fill="both", expand=True, padx=10, pady=10)

        canvas = tk.Canvas(container, bg="#1e1e2e", highlightthickness=0)
        scrollbar = tk.Scrollbar(container, orient="vertical", command=canvas.yview)
        self.scroll_frame = tk.Frame(canvas, bg="#1e1e2e")

        self.scroll_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )

        canvas.create_window((0, 0), window=self.scroll_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)

        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        # Bind mousewheel
        canvas.bind_all("<MouseWheel>", lambda e: canvas.yview_scroll(int(-1*(e.delta/120)), "units"))

        self.load_buttons()

        # Status bar
        self.status_var = tk.StringVar(value="")
        status_bar = tk.Label(
            self.root,
            textvariable=self.status_var,
            font=("Segoe UI", 9),
            bg="#181825",
            fg="#a6e3a1",
            pady=6
        )
        status_bar.pack(fill="x")

        # Divider
        tk.Frame(self.root, bg="#313244", height=1).pack(fill="x")

        # Exit button
        exit_btn = tk.Button(
            self.root,
            text="⏻  Exit App",
            font=("Segoe UI", 10, "bold"),
            bg="#313244",
            fg="#f38ba8",
            activebackground="#f38ba8",
            activeforeground="#1e1e2e",
            relief="flat",
            cursor="hand2",
            pady=10,
            command=self.quit_app
        )
        exit_btn.pack(fill="x", padx=10, pady=8)

        # Hover effects for exit button
        exit_btn.bind("<Enter>", lambda e: exit_btn.config(bg="#f38ba8", fg="#1e1e2e"))
        exit_btn.bind("<Leave>", lambda e: exit_btn.config(bg="#313244", fg="#f38ba8"))

    def load_buttons(self):
        # Clear existing buttons
        for widget in self.scroll_frame.winfo_children():
            widget.destroy()

        items = load_items()

        if not items:
            tk.Label(
                self.scroll_frame,
                text="No items found in items.json",
                font=("Segoe UI", 10),
                bg="#1e1e2e",
                fg="#6c7086",
                pady=20
            ).pack()
            return

        for item in items:
            title = item.get("title", "(no title)")
            content = item.get("content", "")
            self.create_item_button(title, content)

    def create_item_button(self, title, content):
        btn = tk.Button(
            self.scroll_frame,
            text=title,
            font=("Segoe UI", 10),
            bg="#313244",
            fg="#cdd6f4",
            activebackground="#89b4fa",
            activeforeground="#1e1e2e",
            relief="flat",
            cursor="hand2",
            anchor="w",
            padx=16,
            pady=10,
            command=lambda t=title, c=content: self.copy_to_clipboard(t, c)
        )
        btn.pack(fill="x", pady=3)

        # Hover effects
        btn.bind("<Enter>", lambda e, b=btn: b.config(bg="#45475a"))
        btn.bind("<Leave>", lambda e, b=btn: b.config(bg="#313244"))

        # Flash green on click
        def on_click(t=title, c=content, b=btn):
            self.copy_to_clipboard(t, c)
            original_bg = "#313244"
            b.config(bg="#a6e3a1", fg="#1e1e2e")
            self.root.after(400, lambda: b.config(bg=original_bg, fg="#cdd6f4"))

        btn.config(command=on_click)

    def copy_to_clipboard(self, title, content):
        self.root.clipboard_clear()
        self.root.clipboard_append(content)
        self.root.update()
        self.status_var.set(f'✅  "{title}" copied to clipboard!')
        # Clear status after 3 seconds
        self.root.after(3000, lambda: self.status_var.set(""))

    def minimize_app(self):
        self.root.iconify()

    def quit_app(self):
        self.root.destroy()

if __name__ == "__main__":
    root = tk.Tk()
    set_icon(root)
    app = ClipboardApp(root)
    root.mainloop()