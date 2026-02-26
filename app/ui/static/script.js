async function sendMessage() {
    const inputField = document.getElementById("user-input");
    const chatBox = document.getElementById("chat-box");

    const userMessage = inputField.value.trim();
    if (!userMessage) return;

    // Show user message
    chatBox.innerHTML += `<div class="message user">${userMessage}</div>`;
    inputField.value = "";

    // Loading indicator
    chatBox.innerHTML += `<div class="message bot" id="loading">Thinking...</div>`;
    chatBox.scrollTop = chatBox.scrollHeight;

    try {
        const response = await fetch("/ask", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({ question: userMessage })
        });

        const data = await response.json();

        document.getElementById("loading").remove();

        // Show bot answer
        chatBox.innerHTML += `<div class="message bot">${data.answer}</div>`;

        // Show sources if available
        if (data.sources && data.sources.length > 0) {
            chatBox.innerHTML += `
                <div class="message bot">
                    <small><strong>Sources:</strong> ${data.sources.join(", ")}</small>
                </div>
            `;
        }

        chatBox.scrollTop = chatBox.scrollHeight;

    } catch (error) {
        document.getElementById("loading").remove();
        chatBox.innerHTML += `<div class="message bot">Error connecting to server.</div>`;
    }
}

// Allow Enter key to send
document.addEventListener("DOMContentLoaded", function() {
    const inputField = document.getElementById("user-input");
    inputField.addEventListener("keypress", function(e) {
        if (e.key === "Enter") {
            sendMessage();
        }
    });
});