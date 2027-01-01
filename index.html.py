from flask import Flask
app = Flask(__name__)
@app.get("/")
def home():
	return """<h1>WELCOME TO MY PERSONAL WEBSITE!</h1>
h1{
  colour:"red"
	}
	<h2>ABOUT ME</h2>
	<p>I am Srikanth.R, a BCA student.</p>
	<p>I am learning Python and web development and building practical projects with comunicative skills.</p>
 	<h2>MY DREAM</h2>
	<p>My dream is to become a Software Engineer.</p>
	<h2>SKILL</h2>
	<p>AI ML and Data Science.</P>
	<h2>sri</h2>"""
if __name__=="__main__":
	app.run(debug=True)
