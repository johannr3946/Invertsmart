from flask import Flask, render_template, jsonify, request

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/get_asset_data')
def get_asset_data():
    asset = request.args.get('asset', 'AMZN')
    data = {
        "asset": asset,
        "price": 150.25,
        "change": "+1.2%",
        "volume": 1200000
    }
    return jsonify(data)

@app.route('/get_chart_data')
def get_chart_data():
    asset = request.args.get('asset', 'AMZN')
    days = int(request.args.get('days', 30))
    chart_data = [{"day": i + 1, "price": 100 + i * 2} for i in range(days)]
    return jsonify(chart_data)

if __name__ == '__main__':
    app.run(debug=True)
