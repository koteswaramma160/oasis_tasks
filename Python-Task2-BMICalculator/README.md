# BMI Calculator

A Python desktop BMI calculator built with Tkinter. It validates user input, calculates BMI, classifies the result, and saves named records to a local CSV file.

## Features
- Name, weight (kg), and height (metres) inputs
- BMI formula: `weight / (height ** 2)`
- Underweight, Normal, Overweight, and Obese categories
- Input validation and clear error messages
- Saved history in `bmi_records.csv`
- View saved records in a table
- Clear form and result

## Requirements
- Python 3.9 or newer
- Tkinter (included with most standard Python installations)

## Run
```bash
python main.py
```

The CSV file is created automatically in this project folder after the first successful calculation.

## Notes
BMI is a general screening measure and is not a medical diagnosis. The app stores the name and measurements locally in a CSV file on the computer where it runs.
