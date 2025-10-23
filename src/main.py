from flask import jsonify, request, Flask
from error_handler import ErrorHandler
app = Flask(__name__)
import json
@app.route('/', methods = ["GET"])
def test_get():
    response = {
        "message":"Sukses"
    }
    return jsonify(response), 200

@app.route('/', methods = ["POST"])
def test_post():
    response = {
        "message":"Sukses"
    }
    return jsonify(response), 200

@app.route('/multiple', methods = ["GET","POST"])
def test_multiple():
    if request.method == "GET":
        response = {
            "message":"Sukses GET"
        }
        return jsonify(response), 200
    if request.method == "POST":
        response = {
            "message":"Sukses POST"
        }
        return jsonify(response), 200

@app.route('/get-header', methods = ["GET"])
def test_get_header():
    response = {
        "message":request.headers.get("testing","kosong")
    }
    return jsonify(response), 200

@app.route('/query', methods = ["GET"])
def test_get_with_query():
    response = {
        **request.args
    }
    return jsonify(response), 200

@app.route('/response-code', methods = ["GET"])
def test_response_code():
    response = {
        "message":"error"
    }
    return jsonify(response), 422

@app.route('/using-errorhandler', methods = ["GET"])
def using_errorhandler():
    raise ErrorHandler("Using Errorhandler")

@app.route('/body', methods = ["POST"])
def test_post_with_body():
    response = {
            
    }
    try:
        response = {
            **json.loads(request.data)
        }
    except json.JSONDecodeError:
        print("Post body empty")
    return jsonify(response), 200

@app.errorhandler(404)
def page_not_found(error):
    return 'Not Found', 404

@app.errorhandler(500)
def error_server(error):
    return jsonify({
        "message":"Error pada server"
    }), 500

@app.errorhandler(ErrorHandler)
def handle_invalid_usage(error):
    response = jsonify(error.to_dict())
    response.status_code = error.status_code
    return response