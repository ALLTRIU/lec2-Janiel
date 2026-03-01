from flask import Flask, request, jsonify

app = Flask(__name__)

# Root route
@app.route('/')
def home():
    return "Janiel's Personal Expense System API is running!"

# GET Route
@app.route('/info', methods=['GET'])
def info():
    return jsonify({
        "application": "Personal Expense System",
        "version": "1.0",
        "author": "Janiel",
        "status": "Active",
        "description": "Flask API for managing personal expenses"
    })

# POST Route 
@app.route('/message', methods=['POST'])
def message():
    data = request.get_json()
    name = data.get('name', 'User')
    return jsonify({
        "message": f"Hello {name}, the system is ready to store your expense data!"
    })

# Run the app
if __name__ == '__main__':
    app.run(debug=True)