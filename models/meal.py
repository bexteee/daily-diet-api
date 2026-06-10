from database import db
from datetime import datetime

class Meal(db.Model):
  id = db.Column(db.Integer, primary_key=True)
  name = db.Column(db.String(80), nullable=False)
  description = db.Column(db.String(80), nullable=False)
  date_time = db.Column(db.DateTime, nullable=False)
  on_diet = db.Column(db.Boolean, nullable=False, default=False)

  def to_dict(self):
    return {
      "id" : self.id ,
      "name": self.name,
      "description": self.description,
      "date_time": self.date_time.strftime("%Y-%m-%d %H:%M:%S"),
      "on_diet": self.on_diet
    }


  