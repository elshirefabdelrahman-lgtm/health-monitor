from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route('/evaluate', methods=['POST'])
def evaluate():
    data = request.json
    temp = data['temperature']
    hr = data['heart_rate']
    oxy = data['oxygen_level']

    if temp > 39 or hr > 120 or oxy < 90:
        return jsonify({'status': '🚨 حالة خطرة', 'recommendation': 'اذهب للطبيب فورًا'})
    elif temp > 38 or hr > 100 or oxy < 94:
        return jsonify({'status': '⚠️ خطر متوسط', 'recommendation': 'اشرب سوائل وارتاح'})
    else:
        return jsonify({'status': '✅ الحالة طبيعية', 'recommendation': 'استمر على نفس الوضع'})

if __name__ == '__main__':
    app.run()
