const API_URL = "/chat";

window.onload = function () {

    const savedChat = localStorage.getItem("chatHistory");

    if (savedChat) {
        document.getElementById("chat-box").innerHTML = savedChat;
    }

};

async function sendMessage() {

    const input = document.getElementById("message");
    const chat = document.getElementById("chat-box");

    const message = input.value.trim();

    if (message === "") {
        return;
    }

    chat.innerHTML += `<div class="user"><b>You:</b> ${message}</div>`;

    input.value = "";

    // Loading message
    chat.innerHTML += `<div class="bot" id="loading"><b>AI:</b> Typing...</div>`;

    chat.scrollTop = chat.scrollHeight;

    const response = await fetch(API_URL, {

        method: "POST",

        headers: {
            "Content-Type": "application/json"
        },

        body: JSON.stringify({
            message: message
        })

    });

    const data = await response.json();

    document.getElementById("loading").remove();

    chat.innerHTML += `<div class="bot"><b>AI:</b> ${data.response}</div>`;

    // Save chat history
    localStorage.setItem("chatHistory", chat.innerHTML);

    chat.scrollTop = chat.scrollHeight;

}