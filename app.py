from flask import Flask, render_template_string
from flask_cors import CORS  # Import CORS
import time

app = Flask(__name__)
CORS(app)  # Enable CORS for all routes

@app.route('/greet', methods=['GET'])
def greet():
    time.sleep(1)  # Simulate delay
    return render_template_string('''
        <!DOCTYPE html>
        <html>
        <head>
            <title>Greeting</title>
        </head>
        <body>
            <h1>Hello! 🎉</h1>
            <script type="text/javascript">
                var audio = new Audio('https://commondatastorage.googleapis.com/codeskulptor-assets/jump.ogg');
                audio.play();
            </script>
        </body>
        </html>
    ''')

if __name__ == '__main__':
    app.run(debug=True)
