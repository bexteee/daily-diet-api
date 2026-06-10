from flask import Flask, request, jsonify
from database import db
from models.meal import Meal
from datetime import datetime

app = Flask(__name__)
app.config['SECRET_KEY'] = 'your_secret_key'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///database.db'

db.init_app(app)

meals = []
meal_id_control = 1

@app.route('/meal', methods=["POST"])
def create_meal():
  data = request.json
  name = data.get("name")
  description = data.get("description")
  date_time = data.get("date_time")
  on_diet = data.get("on_diet").lower() == "yes"

  if on_diet == "yes": on_diet = True 
  elif on_diet == "no": on_diet = False

  if name and description and date_time and on_diet is not None:
    parsed_time = datetime.strptime(date_time, "%Y-%d-%m %H:%M:%S")
    meal = Meal(name=name, description=description, date_time=parsed_time, on_diet=on_diet)
    db.session.add(meal)
    db.session.commit()
    return jsonify({"message" : f"{meal.name} added successfully!"})
  
  return jsonify({"message" : "Invalid data."}), 400

@app.route('/meal/<int:id_meal>', methods=["PUT"])
def update_meal(id_meal):
  meal = Meal.query.get(id_meal)
  data = request.json

  data = request.json
  name = data.get("name")
  description = data.get("description")
  date_time = data.get("date_time")
  on_diet = data.get("on_diet").lower() == "yes"

  if on_diet == "yes": on_diet = True 
  elif on_diet == "no": on_diet = False

  if meal:
    meal.name = name
    meal.description = description
    meal.date_time = datetime.strptime(date_time, "%Y-%d-%m %H:%M:%S")
    meal.on_diet = on_diet
    db.session.commit()
    return jsonify({"message" : f"Meal {id_meal} updated successfuly!"}), 200
  
  return jsonify({"message" : "Meal not found."}), 400

@app.route("/meal/<int:id_meal>", methods=['DELETE'])
def delete_meal(id_meal):
  meal = Meal.query.get(id_meal)

  if meal:
    db.session.delete(meal)
    db.session.commit()
    return jsonify({"message" : f"{meal.name} deleted successfully!"}), 200
  
  return jsonify({"message" : "Meal not found"}), 400

@app.route('/meal/<int:id_meal>', methods=['GET'])
def get_meal(id_meal):
  meal = Meal.query.get(id_meal)

  if meal:
    return jsonify(meal.to_dict()), 200
  
  return jsonify({"message" : "Meal not found."}), 400

@app.route('/meal', methods=['GET'])
def read_meals():
  meals = Meal.query.all()
  meals_list = []

  for meal in meals:
    meals_list.append(meal.to_dict())

  if len(meals_list) > 0:
    return jsonify(meals_list), 200
  
  return jsonify({"message" : "There are no meals in your list yet."})


if __name__ == "__main__":
  app.run(debug=True)
