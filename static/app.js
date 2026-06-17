const form = document.getElementById("agentForm");
const summary = document.getElementById("summary");
const result = document.getElementById("result");

function readPayload() {
    return {
        name: document.getElementById("name").value,
        year: Number(document.getElementById("year").value),
        month: Number(document.getElementById("month").value),
        day: Number(document.getElementById("day").value),
        hour: Number(document.getElementById("hour").value),
        place_name: document.getElementById("placeName").value,
        latitude: Number(document.getElementById("latitude").value),
        longitude: Number(document.getElementById("longitude").value),
        timezone_offset: Number(document.getElementById("timezoneOffset").value),
        question: document.getElementById("question").value
    };
}

function renderSummary(data) {
    const ascendant = data.chart.ascendant;
    const answer = data.chat_answer;

    summary.hidden = false;
    summary.innerHTML = `
        <h2>${data.agent}</h2>
        <div class="metrics">
            <span>Reading #${data.reading_id}</span>
            <span>Ascendant: ${ascendant.sign} ${ascendant.degree} deg</span>
            <span>${answer.question}</span>
        </div>
        <h3>Key Observations</h3>
        <ul>${answer.key_observations.map((item) => `<li>${item}</li>`).join("")}</ul>
        <h3>Reasoning</h3>
        <ul>${answer.reasoning.map((item) => `<li>${item}</li>`).join("")}</ul>
        <h3>Final Insight</h3>
        <p>${answer.final_insight}</p>
        <h3>Guidance</h3>
        <ul>${answer.guidance.map((item) => `<li>${item}</li>`).join("")}</ul>
    `;
}

form.addEventListener("submit", async (event) => {
    event.preventDefault();

    result.textContent = "Running Swiss Ephemeris calculations...";
    summary.hidden = true;

    const response = await fetch("/agent", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify(readPayload())
    });

    const data = await response.json();

    renderSummary(data);
    result.textContent = JSON.stringify(data, null, 2);
});
