from fastapi import FastAPI, WebSocket, Request
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
import asyncio
import json
import psutil
import time
from typing import Dict

app = FastAPI(title="SEN - Super Artificial Intelligence")

# In-memory state for biological layers
sen_state = {
    "cns": {"status": "active", "load": 45},
    "pns": {"status": "active", "messages": 128},
    "immune": {"status": "healthy", "threats": 0},
    "evolution": {"generation": 7, "fitness": 0.92},
    "scaling": {"cpu": 0, "memory": 0}
}

@app.get("/")
async def root():
    return {"message": "SEN Core Online - Super Artificial Intelligence"}

@app.get("/dashboard", response_class=HTMLResponse)
async def dashboard():
    html = """
    <!DOCTYPE html>
    <html>
    <head>
        <title>SEN - Super Artificial Intelligence</title>
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <style>
            @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700&display=swap');
            
            body {
                font-family: 'Inter', system-ui, sans-serif;
                background: #0a0a0a;
                color: #e0e0e0;
                margin: 0;
                padding: 0;
                min-height: 100vh;
                display: flex;
                flex-direction: column;
                align-items: center;
            }
            
            .header {
                width: 100%;
                max-width: 900px;
                padding: 20px;
                display: flex;
                justify-content: space-between;
                align-items: center;
                border-bottom: 1px solid #1a1a1a;
            }
            
            .logo {
                font-size: 42px;
                font-weight: 700;
                letter-spacing: -2px;
                background: linear-gradient(90deg, #6366f1, #a855f7);
                -webkit-background-clip: text;
                -webkit-text-fill-color: transparent;
            }
            
            .get-started {
                background: linear-gradient(90deg, #3b82f6, #6366f1);
                color: white;
                border: none;
                padding: 12px 32px;
                border-radius: 8px;
                font-weight: 600;
                cursor: pointer;
                font-size: 16px;
                transition: all 0.3s;
            }
            
            .get-started:hover {
                transform: translateY(-2px);
                box-shadow: 0 10px 15px rgba(59, 130, 246, 0.3);
            }
            
            .main {
                width: 100%;
                max-width: 900px;
                padding: 40px 20px;
                text-align: center;
            }
            
            .tag {
                display: inline-block;
                background: rgba(99, 102, 241, 0.15);
                color: #818cf8;
                padding: 6px 20px;
                border-radius: 9999px;
                font-size: 14px;
                font-weight: 600;
                margin-bottom: 16px;
                letter-spacing: 1px;
            }
            
            .title {
                font-size: 64px;
                font-weight: 700;
                margin: 20px 0;
                letter-spacing: -3px;
                color: white;
            }
            
            .subtitle {
                font-size: 20px;
                color: #9ca3af;
                max-width: 600px;
                margin: 0 auto 40px;
                line-height: 1.5;
            }
            
            .launch-btn {
                background: linear-gradient(90deg, #3b82f6, #8b5cf6);
                color: white;
                border: none;
                padding: 18px 48px;
                font-size: 18px;
                font-weight: 700;
                border-radius: 12px;
                cursor: pointer;
                margin: 20px 0;
                transition: all 0.3s;
                box-shadow: 0 10px 30px rgba(59, 130, 246, 0.4);
            }
            
            .launch-btn:hover {
                transform: scale(1.05);
            }
            
            .status {
                margin-top: 30px;
                padding: 12px 24px;
                background: rgba(16, 185, 129, 0.1);
                border: 1px solid #10b981;
                border-radius: 8px;
                color: #34d399;
                font-weight: 500;
            }
            
            .layers {
                display: grid;
                grid-template-columns: repeat(auto-fit, minmax(280px, 1fr));
                gap: 20px;
                margin-top: 40px;
                width: 100%;
            }
            
            .layer-card {
                background: #111827;
                border-radius: 12px;
                padding: 24px;
                border: 1px solid #1f2937;
                text-align: left;
                transition: border-color 0.3s;
            }
            
            .layer-card:hover {
                border-color: #6366f1;
            }
            
            .layer-title {
                color: #a5b4fc;
                font-size: 18px;
                margin-bottom: 12px;
                display: flex;
                align-items: center;
                gap: 8px;
            }
            
            .action-buttons {
                margin-top: 40px;
                display: flex;
                gap: 16px;
                justify-content: center;
                flex-wrap: wrap;
            }
            
            .btn {
                padding: 14px 32px;
                border-radius: 8px;
                font-weight: 600;
                cursor: pointer;
                transition: all 0.2s;
                text-decoration: none;
            }
            
            .btn-primary {
                background: #6366f1;
                color: white;
                border: none;
            }
            
            .btn-secondary {
                background: transparent;
                color: #a5b4fc;
                border: 2px solid #4f46e5;
            }
        </style>
    </head>
    <body>
        <div class="header">
            <div class="logo">SEN</div>
            <button class="get-started" onclick="window.location.reload()">Get Started</button>
        </div>
        
        <div class="main">
            <div class="tag">◆ SUPER ARTIFICIAL INTELLIGENCE PLATFORM</div>
            
            <h1 class="title">SEN OS</h1>
            
            <p class="subtitle">
                Autonomous self-evolving intelligence. Self-healing infrastructure, biological architecture, 
                and continuous evolution. Deploy the future of AI.
            </p>
            
            <button class="launch-btn" onclick="simulateLaunch()">LAUNCH SEN CORE →</button>
            
            <div id="status" class="status">SEN Core Online • Running Autonomously</div>
            
            <div class="layers" id="layers">
                <!-- Populated by JS -->
            </div>
            
            <div class="action-buttons">
                <button class="btn btn-primary" onclick="generateAPI()">Generate New API Endpoint</button>
                <button class="btn btn-secondary" onclick="simulateAPK()">📱 Download Mobile APK (Simulation)</button>
            </div>
        </div>
        
        <script>
            let ws;
            
            const layersData = {
                cns: { icon: "🧠", name: "Central Nervous System", color: "#6366f1" },
                pns: { icon: "🌐", name: "Peripheral Nervous System", color: "#8b5cf6" },
                immune: { icon: "🛡️", name: "Immune System", color: "#10b981" },
                evolution: { icon: "🔄", name: "Evolution Engine", color: "#f59e0b" }
            };
            
            function connect() {
                ws = new WebSocket(`ws://${window.location.host}/ws`);
                ws.onmessage = (event) => {
                    const data = JSON.parse(event.data);
                    
                    let html = '';
                    Object.keys(layersData).forEach(key => {
                        const layer = layersData[key];
                        const val = data[key] || {};
                        html += `
                            <div class="layer-card">
                                <div class="layer-title" style="color: ${layer.color}">
                                    ${layer.icon} ${layer.name}
                                </div>
                                <p><strong>Status:</strong> ${val.status || 'Active'}</p>
                                ${key === 'cns' ? `<p><strong>Load:</strong> ${val.load || 0}%</p>` : ''}
                                ${key === 'pns' ? `<p><strong>Messages:</strong> ${val.messages || 0}</p>` : ''}
                                ${key === 'immune' ? `<p><strong>Threats:</strong> ${val.threats || 0}</p>` : ''}
                                ${key === 'evolution' ? `<p><strong>Generation:</strong> ${val.generation || 1} | Fitness: ${(val.fitness || 0.92).toFixed(2)}</p>` : ''}
                            </div>
                        `;
                    });
                    document.getElementById('layers').innerHTML = html;
                };
                ws.onclose = () => setTimeout(connect, 2000);
            }
            connect();
            
            async function generateAPI() {
                const res = await fetch('/generate_api', {method: 'POST'});
                const data = await res.json();
                alert('✅ SEN autonomously generated: ' + data.endpoint);
            }
            
            function simulateAPK() {
                window.open('/download_apk', '_blank');
            }
            
            function simulateLaunch() {
                document.getElementById('status').innerHTML = '🚀 SEN Core Launched • Self-Evolving...';
                setTimeout(() => {
                    document.getElementById('status').innerHTML = 'SEN Core Online • Running Autonomously ✅';
                }, 1500);
            }
            
            // Keyboard shortcut for power users
            document.addEventListener('keydown', (e) => {
                if (e.key === 'r' && e.ctrlKey) generateAPI();
            });
        </script>
    </body>
    </html>
    """
    return HTMLResponse(html)

@app.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):
    await websocket.accept()
    while True:
        sen_state["scaling"]["cpu"] = psutil.cpu_percent()
        sen_state["scaling"]["memory"] = psutil.virtual_memory().percent
        await websocket.send_text(json.dumps(sen_state))
        await asyncio.sleep(2)

@app.post("/generate_api")
async def generate_api():
    # Simulate self-API generation
    new_endpoint = f"/sen_api_v{int(time.time())}"
    return {"status": "success", "endpoint": new_endpoint, "message": "SEN autonomously extended its API surface"}

@app.get("/download_apk")
async def download_apk():
    # Mock APK download simulation - improved
    html = """
    <html>
    <head><title>SEN Mobile APK</title></head>
    <body style="background:#0a0a0a;color:#00ff9f;font-family:Arial;text-align:center;padding:50px;">
        <h1>🚀 SEN Mobile APK Ready!</h1>
        <p>SEN has autonomously built a mobile version for you.</p>
        <p><strong>Simulation Mode (Replit)</strong></p>
        <p>For real APK: Copy this project to local machine with Flutter and run <code>flutter build apk</code></p>
        <a href="#" onclick="alert('In real environment this would download sen-mobile.apk (8.2 MB)');" style="background:#00ff9f;color:black;padding:15px 30px;text-decoration:none;border-radius:8px;font-weight:bold;">📥 DOWNLOAD SEN APK (SIMULATED)</a>
        <br><br>
        <small>Self-evolving AI at your fingertips</small>
    </body>
    </html>
    """
    return HTMLResponse(html)

# Mount static if needed
# app.mount("/static", StaticFiles(directory="static"), name="static")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8080)
