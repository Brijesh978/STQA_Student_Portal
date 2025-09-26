from flask import Flask, render_template, jsonify
import pandas as pd

app = Flask(__name__)

# Read the Excel file
df = pd.read_excel('Student details.xlsx')

# Set the first row as header
df.columns = df.iloc[0]
df = df[1:].reset_index(drop=True)

# Drop the first column if it's NaN
df = df.drop(df.columns[0], axis=1)

# Clean the Email column by removing mailto links
df['Email'] = df['Email'].str.replace(r' \(mailto:.*\)', '', regex=True)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/student/<enrollment>')
def get_student(enrollment):
    try:
        enrollment_int = int(enrollment)
        student = df[df['Enroll.No..'] == enrollment_int].to_dict('records')
        if student:
            return jsonify(student[0])
        else:
            return jsonify({'error': 'Student not found'}), 404
    except ValueError:
        return jsonify({'error': 'Invalid enrollment number'}), 400

@app.route('/dashboard/<enrollment>')
def dashboard(enrollment):
    try:
        enrollment_int = int(enrollment)
        student = df[df['Enroll.No..'] == enrollment_int].to_dict('records')
        if student:
            return render_template('dashboard.html', student=student[0])
        else:
            return render_template('dashboard.html', error='Student not found')
    except ValueError:
        return render_template('dashboard.html', error='Invalid enrollment number')

if __name__ == '__main__':
    app.run(debug=True)