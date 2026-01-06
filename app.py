from flask import Flask, jsonify
import random

app = Flask(__name__)

class LunarTreatBox:
    def serve_treats(self, amount):
        treats = []
        for _ in range(amount):
            treats.append({
                "shape": "🌙",
                "energy": round(random.uniform(80, 95), 2),
                "night_vision": True,
                "scent": "PIO_favorite"
            })
        return treats

box = LunarTreatBox()

@app.route("/reward", methods=["POST"])
def reward_pio():
    treats = box.serve_treats(3)
    return jsonify({
        "status": "PIO rewarded",
        "treats": treats
    })

@app.route("/")
def home():
    return "🌙 Lunar Treat Engine is running"

if __name__ == "__main__":
    app.run()
