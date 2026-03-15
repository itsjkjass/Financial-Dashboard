"""
Simple System Dashboard
Shows your PC stats in a nice HTML page
"""
import platform
import datetime

info = {
    'System': platform.system(),
    'Computer': platform.node(),
    'Processor': platform.processor()[:50],
    'Python Version': platform.python_version(),
}

html = """<!DOCTYPE html>
<html>
<head>
    <title>My PC Dashboard</title>
    <style>
        body {
            font-family: 'Segoe UI', sans-serif;
            background: linear-gradient(135deg, #1a1a2e, #16213e);
            color: white;
            padding: 40px;
            min-height: 100vh;
        }
        .container {
            max-width: 600px;
            margin: 0 auto;
        }
        h1 {
            color: #e94560;
            border-bottom: 2px solid #e94560;
            padding-bottom: 10px;
        }
        .card {
            background: rgba(255,255,255,0.1);
            border-radius: 15px;
            padding: 20px;
            margin: 15px 0;
        }
        .stat {
            display: flex;
            justify-content: space-between;
            padding: 10px 0;
            border-bottom: 1px solid rgba(255,255,255,0.1);
        }
        .stat:last-child { border-bottom: none; }
        .label { color: #aaa; }
        .value { color: #e94560; font-weight: bold; }
        .time {
            text-align: center;
            color: #aaa;
            margin-top: 30px;
        }
    </style>
</head>
<body>
    <div class="container">
        <h1>PC Dashboard</h1>
        
        <div class="card">
            <div class="stat">
                <span class="label">System</span>
                <span class="value">""" + info['System'] + """</span>
            </div>
            <div class="stat">
                <span class="label">Computer Name</span>
                <span class="value">""" + info['Computer'] + """</span>
            </div>
            <div class="stat">
                <span class="label">Processor</span>
                <span class="value">""" + info['Processor'] + """</span>
            </div>
            <div class="stat">
                <span class="label">Python Version</span>
                <span class="value">""" + info['Python Version'] + """</span>
            </div>
        </div>
        
        <div class="card">
            <div class="stat">
                <span class="label">Workspace</span>
                <span class="value">OpenClaw</span>
            </div>
        </div>
        
        <div class="time">
            Last updated: """ + datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S') + """
        </div>
    </div>
</body>
</html>
"""

with open('C:\\Users\\Administrator\\.openclaw\\workspace\\pc_dashboard.html', 'w', encoding='utf-8') as f:
    f.write(html)

print("Done!")
