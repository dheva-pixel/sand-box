import tkinter as tk
from tkinter import messagebox

# Sample crossword data
CROSSWORD = {
    'grid': [
        ['C', '', '', '', 'A'],
        ['', '', 'A', '', ''],
        ['', 'T', '', 'R', ''],
        ['', '', 'E', '', ''],
        ['D', '', '', '', 'S'],
    ],
    'clues_across': {
        1: "Feline animal (1,1)",
        5: "First letter (1,5)",
        7: "Bird (3,4)",
        9: "Plural of 'is' (5,5)"
    },
    'clues_down': {
        2: "Pet (1,1)",
        3: "Rodent (5,1)",
        4: "To exist (3,3)"
    }
}

class CrosswordApp:
    def __init__(self, master):
        self.master = master
        master.title("Crossword Puzzle")
        self.entries = []
        self.create_grid()
        self.create_clues()
        self.submit_btn = tk.Button(master, text="Check Answers", command=self.check_answers)
        self.submit_btn.grid(row=7, column=0, columnspan=5, pady=10)

    def create_grid(self):
        for r, row in enumerate(CROSSWORD['grid']):
            entry_row = []
            for c, val in enumerate(row):
                if val:
                    e = tk.Entry(self.master, width=2, justify='center', font=('Arial', 18))
                    e.grid(row=r, column=c, padx=2, pady=2)
                    entry_row.append(e)
                else:
                    l = tk.Label(self.master, width=2, height=1, bg='black')
                    l.grid(row=r, column=c, padx=2, pady=2)
                    entry_row.append(None)
            self.entries.append(entry_row)

    def create_clues(self):
        tk.Label(self.master, text="Across:", font=('Arial', 12, 'bold')).grid(row=0, column=6, sticky='w')
        for i, clue in CROSSWORD['clues_across'].items():
            tk.Label(self.master, text=f"{i}. {clue}", wraplength=200, justify='left').grid(row=i, column=6, sticky='w')
        tk.Label(self.master, text="Down:", font=('Arial', 12, 'bold')).grid(row=5, column=6, sticky='w')
        for i, clue in CROSSWORD['clues_down'].items():
            tk.Label(self.master, text=f"{i}. {clue}", wraplength=200, justify='left').grid(row=5+i, column=6, sticky='w')

    def check_answers(self):
        correct = True
        for r, row in enumerate(CROSSWORD['grid']):
            for c, val in enumerate(row):
                if val and self.entries[r][c]:
                    user_val = self.entries[r][c].get().upper()
                    if user_val != val:
                        correct = False
                        self.entries[r][c].config(bg='red')
                    else:
                        self.entries[r][c].config(bg='white')
        if correct:
            messagebox.showinfo("Crossword", "Congratulations! All answers are correct.")
        else:
            messagebox.showinfo("Crossword", "Some answers are incorrect. Try again.")

if __name__ == "__main__":
    root = tk.Tk()
    app = CrosswordApp(root)
    root.mainloop()