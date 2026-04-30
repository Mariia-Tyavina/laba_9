from flask import Flask, render_template, request, redirect, url_for
from flask_sqlalchemy import SQLAlchemy

app = Flask("Step_counter")
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///step.db'
db = SQLAlchemy(app)

class Step(db.Model):
    id = db.Column(db.Integer, primary_key=True) 
    steps = db.Column(db.Integer)
    date = db.Column(db.String(20))  

with app.app_context():
    db.create_all()
    
    
@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        if 'clear' in request.form:
            Step.query.delete()
            db.session.commit()
            return redirect(url_for('index'))
        
        else:
            steps_count = request.form['steps']
            date_from_form = request.form['date']
            
            new_entry = Step(steps=steps_count, date=date_from_form)
            
            db.session.add(new_entry)
            db.session.commit()
            
            return redirect(url_for('index'))
    
    all_entries = Step.query.all()
    
    total_steps = 0
    for entry in all_entries:
        total_steps = total_steps + entry.steps
    
    return render_template('index.html', 
                         entries=all_entries, 
                         total=total_steps)

if __name__ == '__main__':
    app.run()