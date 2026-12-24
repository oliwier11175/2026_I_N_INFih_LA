from hello_world import app
from hello_world.formater import get_formatted
from hello_world.formater import SUPPORTED, PLAIN
from flask import request

moje_imie = "Oliwier"
msg = "Hello World!"


@app.route('/')
def index():
    output = request.args.get('output')
    if not output:
        output = PLAIN
    types = {'json': 'application/json', 'xml': 'application/xml'}
    content_type = types.get(output.lower(), 'text/plain; charset=utf-8')
    body = get_formatted(msg, request.args.get('name') or moje_imie,
                         output.lower())
    return body, {'Content-Type': content_type}


@app.route('/outputs')
def supported_output():
    return ", ".join(SUPPORTED)
