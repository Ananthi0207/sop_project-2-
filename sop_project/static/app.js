function sendMessage() {
    const input = document.getElementById("userInput");
    const message = input.value;
    if (!message) return;

    fetch("/predict", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ message: message })
    })
    .then(res => res.json())
    .then(data => {
        let output = "";

        if (data.error) {
            output = data.error;
        } else {
            output += "Matched symptoms: " + data.matched_symptoms.join(", ") + "\n\n";
            data.predictions.forEach(p => {
                output += `${p.disease} → ${p.confidence}%\n`;
            });
        }

        document.getElementById("chatBox").value += 
            "You: " + message + "\nBot: " + output + "\n\n";

        input.value = "";
    });
}
