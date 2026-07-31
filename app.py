"""
Guild Analytics
app.py

Application entry point.
"""

from flask import Flask
from flask import render_template

from config import HOST
from config import PORT
#from config import DEBUG

from ui import UI
from routes import ROUTES


# ============================================================
# Application
# ============================================================

app = Flask(__name__)


# ============================================================
# Context Processor
# ============================================================

@app.context_processor
def inject_ui():

    return {

        "ui": UI,

    }


# ============================================================
# Route Factory
# ============================================================

def create_view(template_name):

    def view():

        return render_template(template_name)

    return view


# ============================================================
# Register Routes
# ============================================================

for route in ROUTES:

    app.add_url_rule(

        rule=route["path"],

        endpoint=route["endpoint"],

        view_func=create_view(route["template"]),

    )


# ============================================================
# Main
# ============================================================

if __name__ == "__main__":

    app.run(

        host=HOST,

        port=PORT,

#        debug=DEBUG,

    )