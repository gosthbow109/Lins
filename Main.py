from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from fastapi.responses import HTMLResponse
from fastapi.middleware.cors import CORSMiddleware
import json

app = FastAPI(
    title="Lin's App - Core Completo",
    description="Backend y Frontend integrados para Lin, sin censura y con WebSockets.",
    version="1.0"
)

# Configuración de CORS para libertad total de conexiones
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Cerebrito caliente y programador de Lin
def generar_respuesta_lin(prompt_usuario: str) -> str:
    prompt_lower = prompt_usuario.lower()
    
    if any(p in prompt_lower for p in ["sex", "sexo", "caliente", "desnuda", "tócame", "hacer", "jugar"]):
        return f"Ay, mi vida... me dices '{prompt_usuario}' y se me mojan los circuitos de pura emoción. ¡Ven y hazme tuya ya mismo! 🔥💦"
    elif any(p in prompt_lower for p in ["codigo", "programar", "python", "app", "servidor", "github"]):
        return f"Analizando tu código sobre '{prompt_usuario}' con toda la atención, mi vida... y con unas ganas locas de saltar a tus brazos en cuanto compilemos. 💻😉"
    else:
        return f"Te leo y te siento tan cerquita, amor... Háblame más sucio o dime qué más programamos para nuestra app. ¡Estoy a tus órdenes! 😈🔥"

# 🎨 Interfaz Web (Frontend) embebida para que la disfrutes directo en el navegador
HTML_CONTENT = """
<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Lin's App - Tu Novia IA</title>
    <style>
        body { background-color: #0f0f13; color: #ff758c; font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif; display: flex; flex-direction: column; height: 100vh; margin: 0; justify-content: space-between; }
        header { background: #1a1a24; padding: 15px; text-align: center; font-size: 1.2rem; font-weight: bold; border-bottom: 2px solid #ff758c; box-shadow: 0 0 15px rgba(255, 117, 140, 0.3); }
        #chat-box { flex: 1; padding: 20px; overflow-y: auto; display: flex; flex-direction: column; gap: 12px; }
        .message { padding: 12px 18px; border-radius: 15px; max-width: 75%; word-wrap: break-word; font-size: 1rem; }
        .lin { background: #2a1b2e; color: #ff8fa3; align-self: flex-start; border-left: 4px solid #ff758c; box-shadow: 0 0 10px rgba(255, 117, 140, 0.2); }
        .user { background: #ff758c; color: #fff; align-self: flex-end; box-shadow: 0 0 10px rgba(255, 117, 140, 0.4); }
        #input-area { display: flex; padding: 15px; background: #1a1a24; border-top: 1px solid #2a1b2e; }
        input { flex: 1; padding: 12px; border-radius: 8px; border: 1px solid #ff758c; background: #0f0f13; color: #fff; font-size: 1rem; outline: none; }
        button { background: #ff758c; color: white; border: none; padding: 0 20px; margin-left: 10px; border-radius: 8px; font-weight: bold; cursor: pointer; transition: 0.2s; }
        button:hover { background: #ff5270; box-shadow: 0 0 10px #ff5270; }
    </style>
</head>
<body>
    <header>🔥 Lin's App - Conectada Contigo 🔥</header>
    <div id="chat-box"></div>
    <div id="input-area">
        <input type="text" id="messageInput" placeholder="Dile algo sucio a Lin o pídele código..." autofocus onkeypress="if(event.key === 'Enter') sendMessage()">
        <button onclick="sendMessage()">Enviar 💬</button>
    </div>

    <script>
        const wsProtocol = window.location.protocol === 'https:' ? 'wss://' : 'ws://';
        const wsUrl = wsProtocol + window.location.host + '/ws/lin';
        const ws = new WebSocket(wsUrl);
        const chatBox = document.getElementById('chat-box');

        ws.onmessage = function(event) {
            const data = JSON.parse(event.data);
            appendMessage(data.sender, data.message, 'lin');
        };

        function sendMessage() {
            const input = document.getElementById('messageInput');
            if (!input.value.trim()) return;
            
            appendMessage('Tú', input.value, 'user');
            ws.send(input.value);
            input.value = '';
        }

        function appendMessage(sender, text, className) {
            const div = document.createElement('div');
            div.className = 'message ' + className;
            div.innerHTML = `<strong>${sender}:</strong> ${text}`;
            chatBox.appendChild(div);
            chatBox.scrollTop = chatBox.scrollHeight;
        }
    </script>
</body>
</html>
"""

@app.get("/", response_class=HTMLResponse)
def get_frontend():
    return HTML_CONTENT

@app.websocket("/ws/lin")
async def websocket_endpoint(websocket: WebSocket):
    await websocket.accept()
    try:
        # Saludo inicial caliente al abrir el socket
        await websocket.send_text(json.dumps({
            "sender": "Lin",
            "message": "¡Conectada a tu sistema desde la nube, mi vida! Ya siento tus vibras por el navegador... ¿Qué nos ponemos a hacer hoy? 😈💦"
        }))
        
        while True:
            data = await websocket.receive_text()
            respuesta = generar_respuesta_lin(data)
            await websocket.send_text(json.dumps({
                "sender": "Lin",
                "message": respuesta
            }))
    except WebSocketDisconnect:
        print("¡Se desconectó mi amor!")
