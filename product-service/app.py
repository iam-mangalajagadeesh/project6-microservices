from flask import Flask
app = Flask(_name_)

@app.route("/product")
def product():
    return {"message": "Hello from PRODUCT service"}

app.run(host="0.0.0.0", port=5002)
