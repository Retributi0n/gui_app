import tkinter as tk
def calculate_sum():
    num1 = float(entry_num1.get())
    num2 = float(entry_num2.get())
    result_label.config(text=f"Сумма равна: {num1 + num2}")

root = tk.Tk()
root.title("Сумматор")
label_num1 = tk.Label(root, text="Первое число:")
entry_num1 = tk.Entry(root)
label_num2 = tk.Label(root, text="Второе число:")
entry_num2 = tk.Entry(root)
button_calculate = tk.Button(root, text="Вычислить", command=calculate_sum)
result_label = tk.Label(root, text="")
#Расположение элементов
label_num1.pack()
entry_num1.pack()
label_num2.pack()
entry_num2.pack()

button_calculate.pack()
result_label.pack()
root.mainloop()