from flask import Blueprint, request
from flask_jwt_extended import jwt_required, get_jwt_identity
from database import db
from models.todo import Todo

todo_bp = Blueprint("todo", __name__)

@todo_bp.route("", methods=["POST"])
@jwt_required()
def create_todo():
    user_id = get_jwt_identity()
    data = request.json

    todo = Todo(
        title=data["title"],
        description=data.get("description"),
        user_id=user_id
    )

    db.session.add(todo)
    db.session.commit()

    return {"message": "Todo created successfully"}

@todo_bp.route("", methods=["GET"])
@jwt_required()
def get_todos():
    user_id = get_jwt_identity()
    todos = Todo.query.filter_by(user_id=user_id).all()

    return [
        {
            "id": t.id,
            "title": t.title,
            "completed": t.completed
        }
        for t in todos
    ]
