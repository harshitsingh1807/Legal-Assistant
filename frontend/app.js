const API_URL = "http://127.0.0.1:8000/chat";

async function sendMessage() {
    const input = document.getElementById("user-input");
    const chatBox = document.getElementById("chat-box");

    const userMessage = input.value;
    if (!userMessage) return;

    // Show user message
    chatBox.innerHTML += `<div class="message user">${userMessage}</div>`;

    input.value = "";

    try {
        const response = await fetch(API_URL, {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({ question: userMessage })
        });

        const data = await response.json();

        // Show bot response
        chatBox.innerHTML += `<div class="message bot">${data.response}</div>`;

        chatBox.scrollTop = chatBox.scrollHeight;

    } catch (error) {
        chatBox.innerHTML += `<div class="message bot">Error connecting to server</div>`;
    }
}