import pandas as pd
import tkinter as tk
from tkinter import ttk
from pathlib import Path

pd.set_option('display.max_rows', None)
pd.set_option('display.max_columns', None)

def display_column_values():
    column_name = column_var.get()

    if column_name in df.columns:
        values = df[column_name].value_counts().head(10).reset_index()
        values.columns = [column_name, 'Count']

        for i in tree.get_children():
            tree.delete(i)

        for index, row in values.iterrows():
            tree.insert("", index, values=(row[column_name], row['Count']))

def treeview_sort_column(tv, col, reverse):
    l = [(tv.set(k, col), k) for k in tv.get_children('')]
    
    def try_float(val):
        try:
            return float(val)
        except ValueError:
            return val

    l.sort(key=lambda x: try_float(x[0]), reverse=reverse)

    for index, (val, k) in enumerate(l):
        tv.move(k, '', index)

    tv.heading(col, command=lambda: treeview_sort_column(tv, col, not reverse))

def display_full_dataframe():
    full_df_window = tk.Toplevel(root)
    full_df_window.title("DataFrame")
    full_df_window.geometry("600x300")

    top_100_df = df.head(100)

    tree = ttk.Treeview(full_df_window, show="headings")
    tree["columns"] = list(top_100_df.columns)

    for column in top_100_df.columns:
        tree.column(column, anchor=tk.CENTER, stretch=True)
        tree.heading(column, text=column, anchor=tk.CENTER)

    for index, row in top_100_df.iterrows():
        tree.insert("", index, values=tuple(row))

    scrollbar_x = ttk.Scrollbar(full_df_window, orient="horizontal", command=tree.xview)
    
    tree.configure(xscroll=scrollbar_x.set)
    
    tree.pack(fill="both", expand=True)
    scrollbar_x.pack(side="bottom", fill="x")


root = tk.Tk()
root.title("?援대?援?ver 0.0.1 made by castle9612")

PROJECT_ROOT = Path(__file__).resolve().parents[1]
df = pd.read_csv(PROJECT_ROOT / "data" / "train.csv")

columns = df.columns.tolist()

column_var = tk.StringVar(value=columns[0])
column_dropdown = ttk.Combobox(root, textvariable=column_var, values=columns)
column_dropdown.grid(row=0, column=0, padx=10, pady=10)

display_button = tk.Button(root, text="Display Value", command=display_column_values)
display_button.grid(row=0, column=1, padx=10, pady=10)

full_df_button = tk.Button(root, text="print all DataFrame", command=display_full_dataframe)
full_df_button.grid(row=0, column=2, padx=10, pady=10)

tree = ttk.Treeview(root, columns=('Value', 'Count'), show='headings')
tree.heading('Value', text='Value', command=lambda: treeview_sort_column(tree, 'Value', False))
tree.heading('Count', text='Count', command=lambda: treeview_sort_column(tree, 'Count', False))
tree.grid(row=1, column=0, columnspan=3, padx=10, pady=10)

root.mainloop()
