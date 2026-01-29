from flask import Flask
from config import Config
from database import db
from flask_jwt_extended import JWTManager
from routes.auth import auth_bp
from routes.todo import todo_bp

app = Flask(__name__)
app.config.from_object(Config)

# Initialize DB & JWT
db.init_app(app)
jwt = JWTManager(app)

# Register Blueprints
app.register_blueprint(auth_bp, url_prefix="/auth")
app.register_blueprint(todo_bp, url_prefix="/todos")

# Create tables
with app.app_context():
    db.create_all()

@app.route("/")
def home():
    return {"message": "Todo Backend Running"}

if __name__ == "__main__":
    app.run(debug=True)
