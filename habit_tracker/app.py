from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# In-memory storage for habits
habits = []

@app.route('/')
def index():
    return render_template('index.html', habits=habits)

@app.route('/add', methods=['POST'])
def add_habit():
    habit = request.form.get('habit')
    if habit:
        habits.append(habit)
    return redirect(url_for('index'))

@app.route('/delete/<int:habit_id>')
def delete_habit(habit_id):
    if 0 <= habit_id < len(habits):
        habits.pop(habit_id)
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)
