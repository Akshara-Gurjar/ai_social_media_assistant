const form = document.getElementById("calendarForm");
const statusText = document.getElementById("status");
const generateBtn = document.getElementById("generateBtn");
const resultSection = document.getElementById("resultSection");
const calendarResult = document.getElementById("calendarResult");

let generatedRequest = null;
let generatedCalendar = null;

function addEditableField(card, label, value, field, index, multiline = false) {
    const wrapper = document.createElement("label");
    wrapper.textContent = label;
    const input = document.createElement(multiline ? "textarea" : "input");
    if (!multiline) input.type = "text";
    input.value = value ?? "";
    input.dataset.index = index;
    input.dataset.field = field;
    input.addEventListener("input", () => {
        generatedCalendar.calendar[index][field] = input.value;
    });
    wrapper.appendChild(input);
    card.appendChild(wrapper);
}

function renderCalendar() {
    calendarResult.replaceChildren();
    generatedCalendar.calendar.forEach((post, index) => {
        const card = document.createElement("div");
        card.className = "calendar-card";
        const heading = document.createElement("h3");
        heading.textContent = `Post ${index + 1} — ${post.date}`;
        card.appendChild(heading);
        addEditableField(card, "Topic", post.topic, "topic", index);
        addEditableField(card, "Date", post.date, "date", index);
        addEditableField(card, "Format", post.format, "format", index);
        addEditableField(card, "Content Pillar", post.content_pillar, "content_pillar", index);
        addEditableField(card, "Objective", post.objective, "objective", index, true);
        addEditableField(card, "Call to Action", post.cta, "cta", index, true);
        calendarResult.appendChild(card);
    });
    const saveButton = document.createElement("button");
    saveButton.type = "button";
    saveButton.id = "saveCalendarBtn";
    saveButton.textContent = "Save Reviewed Calendar";
    saveButton.addEventListener("click", saveCalendar);
    calendarResult.appendChild(saveButton);
}

async function saveCalendar() {
    const saveButton = document.getElementById("saveCalendarBtn");
    saveButton.disabled = true;
    saveButton.textContent = "Saving...";
    try {
        const response = await fetch("/api/calendar/save", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ request: generatedRequest, calendar: generatedCalendar })
        });
        const result = await response.json();
        if (!response.ok) throw new Error(result.detail || "Unable to save calendar.");
        statusText.textContent = `Calendar saved successfully! ID: ${result.calendar_id}`;
        saveButton.textContent = "Saved Successfully";
    } catch (error) {
        statusText.textContent = `Save error: ${error.message}`;
        saveButton.disabled = false;
        saveButton.textContent = "Retry Save";
    }
}

form.addEventListener("submit", async (event) => {
    event.preventDefault();
    const formData = new FormData(form);
    const data = Object.fromEntries(formData.entries());
    if (new Date(data.end_date) < new Date(data.start_date)) {
        statusText.textContent = "End date must be after start date.";
        return;
    }
    generatedRequest = data;
    generatedCalendar = null;
    generateBtn.disabled = true;
    generateBtn.textContent = "Generating...";
    statusText.textContent = "Gemini AI is generating your calendar...";
    resultSection.hidden = true;
    try {
        const response = await fetch("/api/calendar/generate", {
            method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify(data)
        });
        const result = await response.json();
        if (!response.ok) throw new Error(result.detail || "Calendar generation failed.");
        generatedCalendar = result.data;
        renderCalendar();
        statusText.textContent = "Review and edit each field, then save your calendar.";
        resultSection.hidden = false;
    } catch (error) {
        statusText.textContent = `Error: ${error.message}`;
    } finally {
        generateBtn.disabled = false;
        generateBtn.textContent = "Generate AI Calendar";
    }
});
