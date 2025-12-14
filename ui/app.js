function send() {
  const user = document.getElementById("user").value;
  const msg = document.getElementById("msg").value;
  const chat = document.getElementById("chat");

  if (!user || !msg) return;

  chat.innerHTML += `<div class="message user"><b>Bạn:</b> ${msg}</div>`;
  document.getElementById("msg").value = "";

  const evt = new EventSource(
    `http://localhost:8000/chat/stream?user_id=${user}&message=${encodeURIComponent(msg)}`
  );

  let agentMsg = document.createElement("div");
  agentMsg.className = "message agent";
  agentMsg.innerHTML = "<b>Agent:</b> ";
  chat.appendChild(agentMsg);

  evt.onmessage = (e) => {
    agentMsg.innerHTML += e.data + " ";
    chat.scrollTop = chat.scrollHeight;
  };

  evt.onerror = () => evt.close();
}
