function analyzeError() {
    const language = document.getElementById("language").value;
    const code = document.getElementById("code").value;
    const errorMessage = document.getElementById("error_message").value;
    const analyzeBtn = document.getElementById("analyzeBtn");

    if (!errorMessage.trim()) {
        alert("Please enter an error message.");
        return;
    }

    // Loading state
    analyzeBtn.innerText = "Analyzing...";
    analyzeBtn.disabled = true;

    fetch("/analyze", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({
            language: language,
            code: code,
            error_message: errorMessage
        })
    })
    .then(response => response.json())
    .then(data => {
        document.getElementById("resultCard").style.display = "block";
        document.getElementById("errorFound").innerText = data.error_found || "Not detected";
        document.getElementById("errorCategory").innerText = data.error_category || "N/A";
        document.getElementById("meaning").innerText = data.meaning || "N/A";
        document.getElementById("cause").innerText = data.possible_cause || "N/A";
        document.getElementById("fix").innerText = data.suggested_fix || "N/A";
        document.getElementById("tip").innerText = data.learning_tip || "N/A";
        document.getElementById("sampleCode").innerText = data.sample_corrected_code || "No sample code available.";
        document.getElementById("severity").innerText = data.error_severity || "N/A";
        document.getElementById("confidence").innerText = data.confidence_score || "N/A";

        saveToHistory(data.error_found || "Unknown Error", language);
    })
    .catch(error => {
        console.error("Error:", error);
        alert("Something went wrong while analyzing the error.");
    })
    .finally(() => {
        // Reset button
        analyzeBtn.innerText = "Analyze Error";
        analyzeBtn.disabled = false;
    });
}

function copyFix() {
    const fixText = document.getElementById("fix").innerText;

    navigator.clipboard.writeText(fixText)
        .then(() => {
            alert("Suggested fix copied!");
        })
        .catch(() => {
            alert("Could not copy the fix.");
        });
}

function saveToHistory(errorName, language) {
    let history = JSON.parse(localStorage.getItem("debugmate_history")) || [];

    history.unshift({
        error: errorName,
        language: language
    });

    if (history.length > 5) {
        history = history.slice(0, 5);
    }

    localStorage.setItem("debugmate_history", JSON.stringify(history));
    renderHistory();
}

function renderHistory() {
    const historyList = document.getElementById("historyList");
    let history = JSON.parse(localStorage.getItem("debugmate_history")) || [];

    historyList.innerHTML = "";

    if (history.length === 0) {
        historyList.innerHTML = "<li>No recent errors yet.</li>";
        return;
    }

    history.forEach(item => {
        const li = document.createElement("li");
        li.innerText = `${item.error} (${item.language.toUpperCase()})`;
        historyList.appendChild(li);
    });
}

function clearHistory() {
    localStorage.removeItem("debugmate_history");
    renderHistory();
}

function toggleTheme() {
    const body = document.body;
    const themeBtn = document.getElementById("themeToggle");

    body.classList.toggle("dark-mode");

    if (body.classList.contains("dark-mode")) {
        themeBtn.innerText = "☀️ Light Mode";
        localStorage.setItem("debugmate_theme", "dark");
    } else {
        themeBtn.innerText = "🌙 Dark Mode";
        localStorage.setItem("debugmate_theme", "light");
    }
}

window.onload = function () {
    renderHistory();

    const savedTheme = localStorage.getItem("debugmate_theme");

    if (savedTheme === "dark") {
        document.body.classList.add("dark-mode");
        document.getElementById("themeToggle").innerText = "☀️ Light Mode";
    } else {
        document.getElementById("themeToggle").innerText = "🌙 Dark Mode";
    }
};
