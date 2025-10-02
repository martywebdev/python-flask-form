from datetime import datetime
from flask import Flask, flash, redirect, render_template, request, url_for
from flask_mailman import EmailMessage
from flask_sqlalchemy import SQLAlchemy

from mail import init_mail

app = Flask(__name__)
app.config["SECRET_KEY"] = "myapplication123"
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///data.db"
db = SQLAlchemy(app)
init_mail(app)

class Form(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    first_name = db.Column(db.String(80))
    last_name = db.Column(db.String(80))
    email = db.Column(db.String(80))
    date = db.Column(db.Date)
    occupation = db.Column(db.String(80))


@app.route('/', methods=["GET", "POST"])
def index():
    if request.method == 'POST':
        try:
            required_fields = ['first_name', 'last_name', 'email', 'date']
            data = {field: request.form.get(field) for field in required_fields + ['occupation']}

            # Validate required fields
            if not all(data[field] for field in required_fields):
                flash("Please fill all required fields.", "error")
                return redirect(url_for('index'))

            # Convert date string to date object
            data['date'] = datetime.strptime(data['date'], "%Y-%m-%d").date()

            # Create & insert record in one line
            form_entry = Form(**data)
            db.session.add(form_entry)
            db.session.commit()
            msg = EmailMessage(
                subject="New Job Application",
                body=f"""
                    New application received:

                    Name: {form_entry.first_name} {form_entry.last_name}
                    Email: {form_entry.email}
                    Start Date: {form_entry.date}
                    Occupation: {form_entry.occupation}
                    """,
                                    to=["marty.dentsu@gmail.com"],
                                )
            msg.send()
            flash("Data successfully inserted!", "success")
            return redirect(url_for('index'))

        except Exception as e:
            db.session.rollback()
            flash(f"Error inserting data: {str(e)}", "error")
    return render_template('index.html')


if __name__ == '__main__':
    with app.app_context():
        db.create_all()
        app.run(debug=True, port=5001)
