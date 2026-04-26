from flask import Flask, request, render_template_string, send_file
import qrcode
import io

app = Flask(__name__)

HTML = """
<!DOCTYPE html>
<html>
<head>
    <title>QR Code Generator</title>
</head>
<body style="text-align:center; font-family:Arial;">
    <h2>QR Code Generator</h2>
    <form method="POST">
        <input type="text" name="data" placeholder="Enter text or URL" required style="width:300px; padding:8px;">
        <br><br>
        <button type="submit">Generate QR</button>
    </form>

    {% if qr_generated %}
        <h3>Your QR Code:</h3>
        <img src="/qr?data={{ data }}">
        <br><br>
        <a href="/qr?data={{ data }}" download="qrcode.png">Download</a>
    {% endif %}
</body>
</html>
"""

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        data = request.form['data']
        return render_template_string(HTML, qr_generated=True, data=data)
    return render_template_string(HTML, qr_generated=False)

@app.route('/qr')
def generate_qr():
    data = request.args.get('data', '')

    qr = qrcode.make(data)

    img_io = io.BytesIO()
    qr.save(img_io, 'PNG')
    img_io.seek(0)

    return send_file(img_io, mimetype='image/png')

if __name__ == '__main__':
    app.run(debug=True)