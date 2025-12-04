let context = "";
const messages = document.getElementById("messages");
const input = document.getElementById("input");
const send = document.getElementById("send");

function appendLine(who, text) {
  const div = document.createElement("div");
  div.className = who;
  div.textContent = `${who}: ${text}`;
  messages.appendChild(div);
  messages.scrollTop = messages.scrollHeight;
}

async function sendMessage() {
  const question = input.value.trim();
  if (!question) return;
  appendLine("User", question);
  input.value = "";
  try {
    const res = await fetch("/api/chat", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ question, context })
    });
    const data = await res.json();
    appendLine("Bot", data.reply);
    context = data.context;
  } catch (e) {
    appendLine("Bot", "Error: could not reach server");
  }
}

send.addEventListener("click", sendMessage);
input.addEventListener("keydown", (e) => { if (e.key === "Enter") sendMessage(); });