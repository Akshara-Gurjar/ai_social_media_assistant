
const form = document.getElementById("calendarForm");
const statusText = document.getElementById("status");
const generateBtn = document.getElementById("generateBtn");
const resultSection = document.getElementById("resultSection");
const calendarResult = document.getElementById("calendarResult");


form.addEventListener("submit", async function (event) {

    event.preventDefault();

    const formData = new FormData(form);
    const data = Object.fromEntries(formData.entries());

    if (new Date(data.end_date) < new Date(data.start_date)) {
        statusText.textContent = "End date must be after start date.";
        return;
    }

    generateBtn.disabled = true;
    generateBtn.textContent = "Generating...";
    statusText.textContent = "Gemini AI is generating your calendar...";
    resultSection.hidden = true;

    try {

        const response = await fetch("/api/calendar/generate", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify(data)
        });

        const result = await response.json();

        if (!response.ok) {
            throw new Error(
                typeof result.detail === "string"
                    ? result.detail
                    : JSON.stringify(result.detail)
            );
        }

        statusText.textContent =
            "Calendar generated successfully! ID: " + result.calendar_id;

        calendarResult.innerHTML = "";

        result.data.calendar.forEach(post => {

            const card = document.createElement("div");
            card.className = "calendar-card";

            const heading = document.createElement("h3");
            heading.textContent = post.topic;

            card.appendChild(heading);

            const fields = [
                ["Date", post.date],
                ["Format", post.format],
                ["Content Pillar", post.content_pillar],
                ["Objective", post.objective],
                ["Call to Action", post.cta]
            ];

            fields.forEach(([label, value]) => {
                const paragraph = document.createElement("p");
                paragraph.textContent = label + ": " + value;
                card.appendChild(paragraph);
            });

            calendarResult.appendChild(card);
        });

        resultSection.hidden = false;

    } catch (error) {

        statusText.textContent = "Error: " + error.message;

    } finally {

        generateBtn.disabled = false;
        generateBtn.textContent = "Generate AI Calendar";
    }

});
