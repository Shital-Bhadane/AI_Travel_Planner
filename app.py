from flask import Flask, render_template,request

from google import genai

client = genai.Client(api_key="AIzaSyDBfQt4EJpRg-3xAELE8DrNrJH_5DxYOJc")

app = Flask(__name__)

@app.route('/',methods=['GET','POST'])
def index():
    if request.method == 'GET':
        return render_template('index.html')
    elif request.method == 'POST':
        v1 = request.form.get('inp1')
        v2 = int(request.form.get('inp2'))
        v3 = int(request.form.get('inp3'))
        v4 = request.form.get('inp4')

        response = client.models.generate_content(
            model="gemini-3-flash-preview", contents=f"user want to plan a trip at {v1} and his budget is {v2} he want to stay for {v3} and his interest his {v4} generate {v3} day plan. mandaterly give all the output in html format. make it as moderen website add some animation"
        )
        result = response.text

        return  render_template('result.html', res = result)

#app.run(debug=True)

