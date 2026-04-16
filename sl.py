import tkinter as tk
import random

class FileAllocationDark:
    def __init__(self, root):
        self.root = root
        self.root.title("OS SIM - File Allocation")
        self.root.geometry("1200x750")
        self.root.configure(bg="#000000")

        self.running = False
        self.step = 0
        self.method = None
        self.base_info = ""
        self.selected_start = None
        self.num_blocks = tk.IntVar(value=4)

        # TOP
        top = tk.Frame(root, bg="#0a0a0a")
        top.pack(fill="x")

        tk.Label(top, text="File Allocation Simulator (Interactive Learning)",
                 bg="#0a0a0a", fg="#58a6ff",
                 font=("Segoe UI", 12, "bold")).pack(pady=10)

        # MENU
        menu = tk.Frame(root, bg="#000000")
        menu.pack(pady=10)

        for name, m in [("Contiguous", "contiguous"),
                        ("Linked", "linked"),
                        ("Indexed", "indexed")]:
            tk.Button(menu, text=name,
                      bg="#111111", fg="white",
                      font=("Segoe UI", 10, "bold"),
                      command=lambda x=m: self.switch(x)
                      ).pack(side="left", padx=10)

        # INPUT
        control = tk.Frame(root, bg="#000000")
        control.pack(pady=5)

        tk.Label(control, text="Blocks:", bg="#000000", fg="white").pack(side="left")
        tk.Entry(control, textvariable=self.num_blocks, width=5).pack(side="left", padx=5)

        tk.Label(control, text="(Click block to select START)",
                 bg="#000000", fg="#8b949e").pack(side="left", padx=10)

        # CENTER
        center = tk.Frame(root, bg="#000000")
        center.pack(expand=True)

        self.canvas = tk.Canvas(center, width=700, height=600,
                                bg="#000000", highlightthickness=0)
        self.canvas.pack(side="left", padx=20)
        self.canvas.bind("<Button-1>", self.on_click)

        # SIDE PANEL
        side = tk.Frame(center, bg="#0a0a0a", width=350)
        side.pack(side="left", padx=20, fill="both")

        tk.Label(side, text="LEARNING PANEL",
                 bg="#0a0a0a", fg="#58a6ff",
                 font=("Segoe UI", 12, "bold")).pack(pady=10)

        frame = tk.Frame(side, bg="#0a0a0a")
        frame.pack(fill="both", expand=True)

        scroll = tk.Scrollbar(frame)
        scroll.pack(side="right", fill="y")

        self.info = tk.Text(frame,
                            bg="#0a0a0a", fg="#c9d1d9",
                            font=("Segoe UI", 10),
                            wrap="word",
                            yscrollcommand=scroll.set)

        self.info.pack(fill="both", expand=True)
        scroll.config(command=self.info.yview)

        self.info.insert("1.0", "Select method & click start block\n")
        self.info.config(state="disabled")

        # DIRECTORY PANEL
        tk.Label(side, text="DIRECTORY INFO",
                 bg="#0a0a0a", fg="#f2cc60",
                 font=("Segoe UI", 11, "bold")).pack(pady=5)

        self.dir_info = tk.Label(side,
                                 bg="#0a0a0a", fg="white",
                                 font=("Segoe UI", 10),
                                 justify="left")
        self.dir_info.pack(pady=5)

        self.draw_grid()

    def update_info(self, text):
        self.info.config(state="normal")
        self.info.insert("end", text + "\n")
        self.info.see("end")
        self.info.config(state="disabled")

    def draw_grid(self):
        self.canvas.delete("all")
        self.blocks = {}

        rows, cols = 8, 4
        w, h = 70, 45
        gap = 20
        sx, sy = 60, 40

        for r in range(rows):
            for c in range(cols):
                i = r * cols + c
                x = sx + c*(w+gap)
                y = sy + r*(h+gap)

                self.canvas.create_rectangle(x, y, x+w, y+h,
                                             outline="#2f2f2f")
                self.canvas.create_text(x-12, y+20, text=str(i),
                                        fill="#8b949e", font=("Segoe UI", 8))

                self.blocks[i] = (x, y, x+w, y+h)

    def on_click(self, event):
        for i, (x1, y1, x2, y2) in self.blocks.items():
            if x1 <= event.x <= x2 and y1 <= event.y <= y2:
                self.selected_start = i
                self.draw_grid()

                self.canvas.create_rectangle(x1, y1, x2, y2,
                                             outline="yellow", width=3)

                self.update_info(f"\nSelected Start Block: {i}")
                break

    def switch(self, method):
        if self.selected_start is None:
            self.update_info("⚠ Select start block first")
            return

        self.running = False
        self.step = 0
        self.method = method

        self.dir_info.config(text="")
        self.draw_grid()

        self.update_info("\n" + "="*40)
        self.update_info(f"NEW METHOD: {method.upper()}")
        self.update_info("="*40)

        n = self.num_blocks.get()
        start = self.selected_start
        all_blocks = list(self.blocks.keys())

        if method == "contiguous":
            self.data = list(range(start, min(start+n, 32)))
            self.base_info = (
                "\n=== CONTIGUOUS ALLOCATION ===\n\n"
                "Blocks are stored in continuous memory locations.\n\n"
                "HOW IT WORKS:\n"
                "• OS finds continuous space\n"
                "• Stores blocks sequentially\n"
                "• Only start + length stored\n\n"
                "ADVANTAGES:\n"
                "• Fast access\n"
                "• Simple\n\n"
                "DISADVANTAGES:\n"
                "• Fragmentation\n"
                "• Hard to grow\n\n"
            )

        elif method == "linked":
            self.data = [start] + random.sample(
                [b for b in all_blocks if b != start], n-1)
            self.base_info = (
                "\n=== LINKED ALLOCATION ===\n\n"
                "Blocks are linked using pointers.\n\n"
                "HOW IT WORKS:\n"
                "• Each block points to next\n"
                "• Start block stored\n\n"
                "ADVANTAGES:\n"
                "• No fragmentation\n"
                "• Flexible\n\n"
                "DISADVANTAGES:\n"
                "• Slow access\n"
                "• Pointer overhead\n\n"
            )

        elif method == "indexed":
            self.index = start
            remaining = [b for b in all_blocks if b != start]
            self.data = random.sample(remaining, n)
            self.base_info = (
                "\n=== INDEXED ALLOCATION ===\n\n"
                "Index block stores all addresses.\n\n"
                "HOW IT WORKS:\n"
                "• Index block created\n"
                "• Stores all pointers\n\n"
                "ADVANTAGES:\n"
                "• Direct access\n"
                "• No fragmentation\n\n"
                "DISADVANTAGES:\n"
                "• Extra memory used\n\n"
            )

        self.update_info(self.base_info)
        self.root.after(300, self.start)

    def start(self):
        self.running = True
        self.animate()

    def block(self, i, color, text=""):
        x1, y1, x2, y2 = self.blocks[i]
        self.canvas.create_rectangle(x1, y1, x2, y2,
                                     fill=color, outline="white", width=2)
        self.canvas.create_text((x1+x2)//2, (y1+y2)//2,
                                text=text, fill="black")

    def arrow(self, a, b, color):
        x1, y1, x2, y2 = self.blocks[a]
        x3, y3, x4, y4 = self.blocks[b]
        self.canvas.create_line((x1+x2)//2, (y1+y2)//2,
                                (x3+x4)//2, (y3+y4)//2,
                                arrow=tk.LAST, fill=color, width=2)

    # ✅ UPDATED DIRECTORY INFO
    def show_summary(self):
        if self.method == "contiguous":
            self.update_info(f"\nFINAL: Blocks {self.data}")
            self.dir_info.config(text=(
                "DIRECTORY ENTRY:\n"
                f"Start Block: {self.data[0]}\n"
                f"End Block: {self.data[-1]}\n"
                f"Length: {len(self.data)}\n\n"
                "WHAT IS STORED IN MEMORY:\n"
                f"{self.data}\n\n"
            ))

        elif self.method == "linked":
            chain = " → ".join(map(str, self.data))
            self.update_info(f"\nFINAL: Chain {chain}")
            self.dir_info.config(text=(
                "DIRECTORY ENTRY:\n"
                f"Start Block: {self.data[0]}\n"
                f"Length: {len(self.data)}\n\n"
                "MEMORY STRUCTURE:\n"
                f"{chain}\n\n"
            ))

        elif self.method == "indexed":
            self.update_info(f"\nFINAL: Index {self.index} → {self.data}")
            self.dir_info.config(text=(
                "DIRECTORY ENTRY:\n"
                f"Index Block: {self.index}\n"
                f"Length: {len(self.data)}\n\n"
                "INDEX BLOCK STORES:\n"
                f"{self.data}\n\n"
            ))

    def animate(self):
        if not self.running:
            return

        if self.method == "contiguous":
            if self.step < len(self.data):
                b = self.data[self.step]
                self.block(b, "#2ea043", "F")
                self.update_info(f"Step {self.step+1}: Block {b} allocated sequentially")
            else:
                self.running = False
                self.show_summary()

        elif self.method == "linked":
            if self.step < len(self.data):
                b = self.data[self.step]
                self.block(b, "#1f6feb", "D")
                if self.step > 0:
                    self.arrow(self.data[self.step-1], b, "#58a6ff")
                self.update_info(f"Step {self.step+1}: Block {b} linked")
            else:
                self.running = False
                self.show_summary()

        elif self.method == "indexed":
            if self.step == 0:
                self.block(self.index, "#a371f7", "IDX")
                self.update_info(f"Step 1: Index Block {self.index} created")
            elif self.step <= len(self.data):
                b = self.data[self.step-1]
                self.block(b, "#f85149", "D")
                self.arrow(self.index, b, "#a371f7")
                self.update_info(f"Step {self.step+1}: Block {b} stored in index")
            else:
                self.running = False
                self.show_summary()

        self.step += 1
        self.root.after(600, self.animate)


root = tk.Tk()
app = FileAllocationDark(root)
root.mainloop()