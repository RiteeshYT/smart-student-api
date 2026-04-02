from flask import Blueprint, jsonify, request
from app.services.students_services import add_student, get_students, update_students, delete_students

main = Blueprint("main", __name__)

@main.route("/students", methods=["POST"])
def add_students():   #add students

    data = request.json
    name = data.get("name")
    marks = data.get("marks")

    if not name or not isinstance(name, str):   
        return jsonify({"error":"name must be string!"}), 400
    
    if marks is None:
        return jsonify({"error":"Marks Required"}), 400

    try:
        marks = int(marks)
    except:
        return jsonify({"error":"marks must be a number"}), 400
    
        
    if marks < 0 or marks > 100:
        return jsonify({"error":"Marks must be in range (0 to 100)"}), 400
    
    
    result = add_student(name, marks)
    
    if not result:
     return jsonify({"Message":"Student added"}), 500

@main.route("/students", methods=["GET"])
def total_students():  #total students

    students = get_students()
    return jsonify(students)

@main.route("/students/<int:id>", methods=["DELETE"])
def delete_student(id): #To delete
    result = delete_students(id)

    if not result:
        return jsonify({"error":"failed to add student"}), 500
    
    return jsonify({"message":"Student deleted"})

@main.route("/students/<int:id>", methods=["PUT"])
def update_student(id): #to update
    data = request.json

    name = data.get("name")
    marks = data.get("marks")

    if not name or marks is None:
        return jsonify({"error":"No data Found"}), 400
    
    result = update_students(id, name, marks)

    if not result:
        return jsonify({"error":"Student not found"}), 404
    
    return jsonify({"message": "student updated"})