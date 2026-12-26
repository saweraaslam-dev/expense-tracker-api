from flask import Blueprint, request, jsonify
from werkzeug.security import generate_password_hash, check_password_hash
from flask_jwt_extended import create_access_token, jwt_required, get_jwt_identity
from models import db, User, Expense

api = Blueprint('api', __name__)

# ---------------- AUTH ROUTES ----------------

@api.route('/register', methods=['POST'])
def register():
    data = request.get_json()
    if User.query.filter_by(username=data['username']).first():
        return jsonify({"message": "Username already exists"}), 400
    
    hashed_pw = generate_password_hash(data['password'])
    new_user = User(username=data['username'], password=hashed_pw)
    db.session.add(new_user)
    db.session.commit()
    return jsonify({"message": "User registered successfully"}), 201

@api.route('/login', methods=['POST'])
def login():
    data = request.get_json()
    user = User.query.filter_by(username=data['username']).first()
    
    if not user or not check_password_hash(user.password, data['password']):
        return jsonify({"message": "Invalid credentials"}), 401
    
    token = create_access_token(identity=str(user.id))
    return jsonify({"access_token": token}), 200

# ---------------- CRUD ROUTES ----------------

# 1. CREATE
@api.route('/expenses', methods=['POST'])
@jwt_required()
def add_expense():
    current_user_id = int(get_jwt_identity())
    data = request.get_json()
    
    new_expense = Expense(
        title=data['title'],
        amount=data['amount'],
        category=data['category'],
        user_id=current_user_id
    )
    db.session.add(new_expense)
    db.session.commit()
    return jsonify({"message": "Expense added", "id": new_expense.id}), 201

# 2. READ
@api.route('/expenses', methods=['GET'])
@jwt_required()
def get_expenses():
    current_user_id = int(get_jwt_identity())
    expenses = Expense.query.filter_by(user_id=current_user_id).all()
    
    result = [
        {
            "id": e.id,
            "title": e.title,
            "amount": e.amount,
            "category": e.category,
            "date": e.created_at.strftime("%Y-%m-%d")
        } for e in expenses
    ]
    return jsonify(result), 200

# 3. UPDATE
@api.route('/expenses/<int:id>', methods=['PUT'])
@jwt_required()
def update_expense(id):
    current_user_id = int(get_jwt_identity())
    expense = Expense.query.filter_by(id=id, user_id=current_user_id).first()
    
    if not expense:
        return jsonify({"message": "Expense not found"}), 404
    
    data = request.get_json()
    expense.title = data.get('title', expense.title)
    expense.amount = data.get('amount', expense.amount)
    expense.category = data.get('category', expense.category)
    db.session.commit()
    return jsonify({"message": "Expense updated"}), 200

# 4. DELETE
@api.route('/expenses/<int:id>', methods=['DELETE'])
@jwt_required()
def delete_expense(id):
    current_user_id = int(get_jwt_identity())
    expense = Expense.query.filter_by(id=id, user_id=current_user_id).first()
    
    if not expense:
        return jsonify({"message": "Expense not found"}), 404
    
    db.session.delete(expense)
    db.session.commit()
    return jsonify({"message": "Expense deleted"}), 200