from flask import Flask
import subprocess

app = Flask(__name__)

@app.route('/')
def index():
    try:
        subprocess.run(['python', 'program.py'])
        return "Program executed successfully."
    except Exception as e:
        return f"Error executing program: {str(e)}"

if __name__ == '__main__':
    app.run(debug=True)
