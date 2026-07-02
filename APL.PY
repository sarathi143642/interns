from flask import Flask, render_template_string
import pandas as pd

app = Flask(__name__)

HTML = """
<!DOCTYPE html>
<html>
<head>
    <title>Excel Details</title>

    <style>
        body{
            font-family: Arial, sans-serif;
            background:#f4f4f4;
            margin:40px;
        }

        h2{
            text-align:center;
            color:#333;
        }

        table{
            width:100%;
            border-collapse:collapse;
            background:white;
            box-shadow:0 0 10px rgba(0,0,0,0.2);
        }

        th{
            background:#007BFF;
            color:white;
            padding:12px;
        }

        td{
            padding:10px;
            text-align:center;
        }

        tr:nth-child(even){
            background:#f2f2f2;
        }

        tr:hover{
            background:#ddd;
        }
    </style>
</head>
<body>

<h2>Excel Details</h2>

{{ table|safe }}

</body>
</html>
"""

@app.route("/")
def home():
    df = pd.read_excel("12(1).xlsx")
    table = df.to_html(index=False, classes="table", border=0)
    return render_template_string(HTML, table=table)

if __name__ == "__main__":
    app.run(debug=True)