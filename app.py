from flask import Flask
app=Flask(__name__)
@app.route("/")
def home():
    return"<h1>College FAQ Helper</h1><p>it works.</p>"
@app.route("/about")
def about():
    return "<p>Bulid by Ms.M.Gomathi</p>"
if __name__=="__main__":
    app.run(debug=True)
