import os
from dotenv import load_dotenv
from flask_mailman import Mail

load_dotenv()

# Create Mail instance (not tied to an app yet)
mail = Mail()

def init_mail(app):
    """Initialize mail with app config."""
    app.config.update(
        MAIL_SERVER=os.getenv("MAIL_HOST"),
        MAIL_PORT=int(os.getenv("MAIL_PORT", 587)),
        MAIL_USE_TLS=os.getenv("MAIL_USE_TLS", "True") == "True",
        MAIL_USERNAME=os.getenv("MAIL_EMAIL"),
        MAIL_PASSWORD=os.getenv("MAIL_EMAIL_KEY"),
        MAIL_DEFAULT_SENDER=os.getenv("MAIL_DEFAULT_SENDER"),
    )
    mail.init_app(app)
    return mail
