function sendMessage() {
    const input = document.getElementById("userInput");
    const message = input.value;

    if (message === "") return;

    const chatbox = document.getElementById("chatbox");

    chatbox.innerHTML += "<p><strong>You:</strong> " + message + "</p>";

    fetch("/ask", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({ message: message })
    })
    .then(response => response.json())
    .then(data => {
        chatbox.innerHTML += "<p><strong>AI:</strong> " + data.reply + "</p>";
        chatbox.scrollTop = chatbox.scrollHeight;
    });

    input.value = "";
}
