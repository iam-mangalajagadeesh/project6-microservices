from flask import Flask
app = Flask(_name_)

@app.route("/user")
def user():
    return {"message": "Hello from USER service"}

app.run(host="0.0.0.0", port=5001)
