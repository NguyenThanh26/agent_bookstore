from fastapi import FastAPI
from fastapi.responses import HTMLResponse, StreamingResponse
from dotenv import load_dotenv
import asyncio

load_dotenv()

from agent.graph import build_graph

app = FastAPI()
graph = build_graph()


# =====================
# 1. Trang chat UI
# =====================
@app.get("/", response_class=HTMLResponse)
async def home():
    return """
<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<title>📚 Bookstore Agent</title>
<style>
body { font-family: Arial; background: #f5f5f5; }
#chat { width: 600px; margin: 30px auto; background: white; padding: 20px; border-radius: 8px; }
#messages { height: 300px; overflow-y: auto; border: 1px solid #ddd; padding: 10px; }
.user { color: blue; }
.bot { color: green; }
</style>
</head>

<body>
<div id="chat">
  <h3>📚 Bookstore Chat</h3>
  <div id="messages"></div><br>
  <input id="msg" style="width:80%" placeholder="Nhập câu hỏi..." />
  <button onclick="send()">Send</button>
</div>

<script>
const userId = "user_1";

function addMessage(text, cls) {
  const div = document.createElement("div");
  div.className = cls;
  div.innerText = text;
  document.getElementById("messages").appendChild(div);
}

function send() {
  const msgInput = document.getElementById("msg");
  const msg = msgInput.value;
  msgInput.value = "";

  addMessage("You: " + msg, "user");

  fetch("/chat/stream", {
    method: "POST",
    headers: {"Content-Type":"application/json"},
    body: JSON.stringify({
      user_id: userId,
      message: msg
    })
  }).then(res => {
    const reader = res.body.getReader();
    const decoder = new TextDecoder();
    let botText = "";

    function read() {
      reader.read().then(({done, value}) => {
        if (done) {
          addMessage("Bot: " + botText, "bot");
          return;
        }
        botText += decoder.decode(value);
        read();
      });
    }
    read();
  });
}
</script>
</body>
</html>
"""


# =====================
# 2. Chat streaming
# =====================
@app.post("/chat/stream")
async def chat_stream(data: dict):
    user_id = data["user_id"]
    message = data["message"]

    state = {
        "user_id": user_id,
        "message": message,
        "response": ""
    }

    result = await graph.ainvoke(state)
    text = result["response"]

    async def event_stream():
        for word in text.split():
            yield word + " "
            await asyncio.sleep(0.03)

    return StreamingResponse(event_stream(), media_type="text/plain")
