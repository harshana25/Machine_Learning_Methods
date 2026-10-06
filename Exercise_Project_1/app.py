# import the modules
import tkinter as tk
from tkinter import messagebox
from tkinter import ttk
import joblib
import pandas as pd

# Load the model
model = joblib.load('model.pkl')

# create the main application window
window = tk.Tk()

window.title("Real Estate Price Predictor")

window.geometry("500x700")

# create the title for the app
title = tk.Label(
    window,
    text="Real Estate Price Predictor",
    font=("Arial", 20, "bold")
)

title.pack(pady=20)

# function to create the normal input fields
def create_input(label_text):

    label = tk.Label(
        window,
        text=label_text,
        font=("Arial", 11)
    )

    label.pack()

    entry = tk.Entry(
        window,
        width=30
    )

    entry.pack(pady=5)

    return entry

# Function to create "yes" / "no" dropdown
def create_yes_no_input(label_text):

    label = tk.Label(
        window,
        text=label_text,
        font=("Arial", 11)
    )

    label.pack()

    combo = ttk.Combobox(
        window,
        values=["Yes", "No"],
        state="readonly",
        width=27
    )

    combo.pack(pady=5)

    # Default value
    combo.set("No")

    return combo

# create the input fields

square_feet_entry = create_input(
    "Square Feet"
)

bedrooms_entry = create_input(
    "Number of Bedrooms"
)

bathrooms_entry = create_input(
    "Number of Bathrooms"
)

floors_entry = create_input(
    "Number of Floors"
)

year_built_entry = create_input(
    "Year Built"
)

garden_entry = create_yes_no_input(
    "Has Garden?"
)

pool_entry = create_yes_no_input(
    "Has Pool?"
)

garage_entry = create_input(
    "Garage Size"
)

location_entry = create_input(
    "Location Score"
)

distance_entry = create_input(
    "Distance to Center"
)

# function to predic the housing price
def predict_price():

    try:
        
        # Get values from normal input fields

        square_feet = float(
            square_feet_entry.get()
        )

        bedrooms = float(
            bedrooms_entry.get()
        )

        bathrooms = float(
            bathrooms_entry.get()
        )

        floors = float(
            floors_entry.get()
        )

        year_built = float(
            year_built_entry.get()
        )

        garage_size = float(
            garage_entry.get()
        )

        location_score = float(
            location_entry.get()
        )

        distance = float(
            distance_entry.get()
        )

        # Convert Yes/No to 1/0
        if garden_entry.get() == "Yes":
            garden = 1
        else:
            garden = 0

        if pool_entry.get() == "Yes":
            pool = 1
        else:
            pool = 0

        # Create input array
        input_data = pd.DataFrame([{
            "Square_Feet": square_feet,
            "Num_Bedrooms": bedrooms,
            "Num_Bathrooms": bathrooms,
            "Num_Floors": floors,
            "Year_Built": year_built,
            "Has_Garden": garden,
            "Has_Pool": pool,
            "Garage_Size": garage_size,
            "Location_Score": location_score,
            "Distance_to_Center": distance
        }])


    
        # Make prediction
        prediction = model.predict(input_data)

        # Display prediction
        result_label.config(
            text=f"Predicted Price: €{prediction[0]:,.2f}"
        )

    
    # Handle invalid input
    
    except ValueError:

        messagebox.showerror(
            "Invalid Input",
            "Please enter valid numbers in all fields."
        )



# Create Predict button
predict_button = tk.Button(
    window,
    text="Predict Price",
    command=predict_price,
    font=("Arial", 12, "bold"),
    width=20
)

predict_button.pack(pady=20)



# Create result label

result_label = tk.Label(
    window,
    text="Predicted Price: ",
    font=("Arial", 15, "bold")
)

result_label.pack(pady=10)


# Start the application
window.mainloop()
