from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <html>
    <head>
        <title>DNS AI Monitor</title>
        <script src="https://cdn.jsdelivr.net/npm/chart.js"></script>

        <style>
            body {
                background:#0f172a;
                color:white;
                font-family:Arial;
                margin:0;
            }

            h1 {
                text-align:center;
                padding:15px;
                background:#020617;
            }

            .container {
                display:flex;
                height:90vh;
            }

            .left {
                width:40%;
                padding:20px;
                overflow-y:auto;
                border-right:1px solid #333;
            }

            .right {
                width:60%;
                padding:20px;
            }

            .card {
                padding:12px;
                margin:10px 0;
                border-radius:10px;
                font-weight:bold;
                transition:0.3s;
            }

            .safe {
                background:#14532d;
            }

            .bad {
                background:#7f1d1d;
            }

            .card:hover {
                transform:scale(1.02);
            }

            canvas {
                background:#1e293b;
                padding:20px;
                border-radius:15px;
            }
        </style>
    </head>

    <body>

        <h1>⚠ DNS AI Monitor</h1>

        <div class="container">

            <div class="left">
                <h2>Visited Websites</h2>
                <div id="list"></div>
            </div>

            <div class="right">
                <h2>Graph</h2>
                <canvas id="chart"></canvas>
            </div>

        </div>

        <script>

        let chart;

        async function loadData(){

            let res = await fetch("http://127.0.0.1:8000/data");
            let data = await res.json();

            let list = document.getElementById("list");
            list.innerHTML = "";

            let safe = 0;
            let bad = 0;

            data.forEach(item => {

                let div = document.createElement("div");

                if(item.status === "SAFE"){
                    div.className = "card safe";
                    safe++;
                } else {
                    div.className = "card bad";
                    bad++;
                }

                div.innerText = item.domain + " → " + item.status;
                list.appendChild(div);
            });

            // destroy old chart
            if(chart){
                chart.destroy();
            }

            let ctx = document.getElementById("chart");

            chart = new Chart(ctx, {
                type: "bar",
                data: {
                    labels: ["SAFE", "SUSPICIOUS"],
                    datasets: [{
                        label: "DNS Results",
                        data: [safe, bad],
                        backgroundColor: ["green", "red"]
                    }]
                },
                options: {
                    plugins: {
                        legend: {
                            labels: { color: "white" }
                        }
                    },
                    scales: {
                        x: {
                            ticks: { color: "white" }
                        },
                        y: {
                            ticks: { color: "white" }
                        }
                    }
                }
            });

        }

        setInterval(loadData, 2000);
        loadData();

        </script>

    </body>
    </html>
    """

app.run(port=5000)