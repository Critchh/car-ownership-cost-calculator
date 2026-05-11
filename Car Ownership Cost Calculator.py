# Name: Christian Valles
# Date: May 1 2026
# Class: ITSE 1402
# Program: Car Ownership Cost Calculator
# Purpose: This program calculates the monthly and yearly cost of owning a car using a GUI.

# Libraries used in the program
import tkinter as tk
from tkinter import messagebox
import datetime

# List used to store calculation history
calculation_history = []


# Function explanation:
# This function calculates the total monthly cost by adding all expenses in the list.
def calculate_monthly_cost(expenses):
    return sum(expenses)


# Function explanation:
# This function calculates the yearly cost by multiplying monthly total by 12.
def calculate_yearly_cost(monthly_total):
    return monthly_total * 12


# Start of Try/Except and Data Validation
def calculate_cost():
    try:
        car_payment = float(car_payment_entry.get())
        insurance = float(insurance_entry.get())
        gas = float(gas_entry.get())
        maintenance = float(maintenance_entry.get())
        other_expenses = float(other_entry.get())

        # Data validation: values cannot be negative
        if car_payment < 0 or insurance < 0 or gas < 0 or maintenance < 0 or other_expenses < 0:
            messagebox.showerror("Invalid Input", "Please enter positive numbers only.")
            return

        # Store expense data in a list
        expenses = [car_payment, insurance, gas, maintenance, other_expenses]

        monthly_total = calculate_monthly_cost(expenses)
        yearly_total = calculate_yearly_cost(monthly_total)

        # Store result in calculation history list
        calculation_history.append(monthly_total)

        monthly_result_label.config(text=f"Monthly Cost: ${monthly_total:.2f}")
        yearly_result_label.config(text=f"Yearly Cost: ${yearly_total:.2f}")
        status_label.config(text=f"Success! Calculations completed: {len(calculation_history)}")

    except ValueError:
        messagebox.showerror("Invalid Input", "Please enter numbers only.")
        status_label.config(text="Invalid input entered.")


def clear_fields():
    car_payment_entry.delete(0, tk.END)
    insurance_entry.delete(0, tk.END)
    gas_entry.delete(0, tk.END)
    maintenance_entry.delete(0, tk.END)
    other_entry.delete(0, tk.END)

    monthly_result_label.config(text="Monthly Cost: $0.00")
    yearly_result_label.config(text="Yearly Cost: $0.00")
    status_label.config(text="Fields cleared.")


def exit_program():
    root.destroy()


# GUI window/form
root = tk.Tk()
root.title("Car Ownership Cost Calculator")
root.geometry("450x480")

title_label = tk.Label(root, text="Car Ownership Cost Calculator", font=("Arial", 16, "bold"))
title_label.pack(pady=10)

date_label = tk.Label(root, text=f"Date: {datetime.date.today()}")
date_label.pack()

title_label = tk.Label(root, text="Please only enter monthly expenses:", font=("Arial", 10, "bold"))
title_label.pack(pady=10)

form_frame = tk.Frame(root)
form_frame.pack(pady=10)

tk.Label(form_frame, text="Car Payment:").grid(row=0, column=0, sticky="e", padx=5, pady=5)
car_payment_entry = tk.Entry(form_frame)
car_payment_entry.grid(row=0, column=1, padx=5, pady=5)

tk.Label(form_frame, text="Insurance:").grid(row=1, column=0, sticky="e", padx=5, pady=5)
insurance_entry = tk.Entry(form_frame)
insurance_entry.grid(row=1, column=1, padx=5, pady=5)

tk.Label(form_frame, text="Gas:").grid(row=2, column=0, sticky="e", padx=5, pady=5)
gas_entry = tk.Entry(form_frame)
gas_entry.grid(row=2, column=1, padx=5, pady=5)

tk.Label(form_frame, text="Maintenance:").grid(row=3, column=0, sticky="e", padx=5, pady=5)
maintenance_entry = tk.Entry(form_frame)
maintenance_entry.grid(row=3, column=1, padx=5, pady=5)

tk.Label(form_frame, text="Other Expenses:").grid(row=4, column=0, sticky="e", padx=5, pady=5)
other_entry = tk.Entry(form_frame)
other_entry.grid(row=4, column=1, padx=5, pady=5)

button_frame = tk.Frame(root)
button_frame.pack(pady=10)

calculate_button = tk.Button(button_frame, text="Calculate", command=calculate_cost)
calculate_button.grid(row=0, column=0, padx=5)

clear_button = tk.Button(button_frame, text="Clear", command=clear_fields)
clear_button.grid(row=0, column=1, padx=5)

exit_button = tk.Button(button_frame, text="Exit", command=exit_program)
exit_button.grid(row=0, column=2, padx=5)

monthly_result_label = tk.Label(root, text="Monthly Cost: $0.00", font=("Arial", 12))
monthly_result_label.pack(pady=5)

yearly_result_label = tk.Label(root, text="Yearly Cost: $0.00", font=("Arial", 12))
yearly_result_label.pack(pady=5)

status_label = tk.Label(root, text="Status: Waiting for input.")
status_label.pack(pady=10)

root.mainloop()
