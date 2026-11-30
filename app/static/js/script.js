
function speakAnswer() {
    const result = document.getElementById("result");
    const language = document.getElementById("language").value;

    const text = result.innerText;

    if (!text.trim()) {
        alert("Please ask a question first!");
        return;
    }

    window.speechSynthesis.cancel();

    const utterance = new SpeechSynthesisUtterance(text);

    utterance.lang = language === "te"
        ? "te-IN"
        : "en-IN";

    utterance.rate = 0.9;
    utterance.pitch = 1;

    utterance.onstart = () => {
        console.log("Voice started:", utterance.lang);
    };

    utterance.onerror = (event) => {
        console.error("Speech error:", event.error);
    };

    window.speechSynthesis.speak(utterance);
}
