const historyStatus = document.getElementById("historyStatus");
const historyResult = document.getElementById("historyResult");

const detailSection = document.getElementById("detailSection");
const detailResult = document.getElementById("detailResult");

const captionHistoryStatus =
    document.getElementById("captionHistoryStatus");

const captionHistoryResult =
    document.getElementById("captionHistoryResult");

const sentimentHistoryStatus =
    document.getElementById("sentimentHistoryStatus");

const sentimentHistoryResult =
    document.getElementById("sentimentHistoryResult");


function createParagraph(text) {
    const p = document.createElement("p");
    p.textContent = text;
    return p;
}


// Calendar History
async function loadHistory() {
    try {
        const response = await fetch("/api/calendar/history");
        const result = await response.json();

        if (!response.ok) {
            throw new Error(result.detail || "Unable to load calendars");
        }

        historyResult.innerHTML = "";

        historyStatus.textContent =
            "Total Calendars: " + result.total_calendars;

        if (!result.data || result.data.length === 0) {
            historyStatus.textContent = "No calendar history found.";
            return;
        }

        result.data.forEach(calendar => {
            const card = document.createElement("div");
            card.className = "calendar-card";

            const title = document.createElement("h3");
            title.textContent = calendar.business_name;
            card.appendChild(title);

            [
                "Calendar ID: " + calendar.id,
                "Platform: " + calendar.platform,
                "Goal: " + calendar.marketing_goal,
                "Start Date: " + calendar.start_date,
                "End Date: " + calendar.end_date
            ].forEach(item => {
                card.appendChild(createParagraph(item));
            });

            const button = document.createElement("button");
            button.textContent = "View Details";

            button.addEventListener("click", () => {
                loadDetails(calendar.id);
            });

            card.appendChild(button);
            historyResult.appendChild(card);
        });

    } catch (error) {
        historyStatus.textContent = "Error: " + error.message;
    }
}


// Calendar Details
async function loadDetails(calendarId) {
    try {
        const response = await fetch(
            `/api/calendar/history/${calendarId}`
        );

        const result = await response.json();

        if (!response.ok) {
            throw new Error(result.detail || "Unable to load details");
        }

        detailResult.innerHTML = "";

        const data = result.data;

        const heading = document.createElement("h3");
        heading.textContent = data.business_name;
        detailResult.appendChild(heading);

        [
            ["Platform", data.platform],
            ["Target Audience", data.target_audience],
            ["Marketing Goal", data.marketing_goal],
            ["Posting Frequency", data.posting_frequency],
            ["Brand Tone", data.brand_tone]
        ].forEach(([label, value]) => {
            detailResult.appendChild(
                createParagraph(label + ": " + value)
            );
        });

        (data.generated_calendar || []).forEach(post => {
            const card = document.createElement("div");
            card.className = "calendar-card";

            const title = document.createElement("h3");
            title.textContent = post.topic;
            card.appendChild(title);

            [
                ["Date", post.date],
                ["Format", post.format],
                ["Content Pillar", post.content_pillar],
                ["Objective", post.objective],
                ["Call to Action", post.cta]
            ].forEach(([label, value]) => {
                card.appendChild(
                    createParagraph(label + ": " + (value ?? "N/A"))
                );
            });

            detailResult.appendChild(card);
        });

        detailSection.hidden = false;
        detailSection.scrollIntoView({ behavior: "smooth" });

    } catch (error) {
        alert(error.message);
    }
}


// Caption History
async function loadCaptionHistory() {
    try {
        const response = await fetch("/api/captions/history");
        const result = await response.json();

        if (!response.ok) {
            throw new Error(result.detail || "Unable to load captions");
        }

        captionHistoryResult.innerHTML = "";

        captionHistoryStatus.textContent =
            "Total Saved Captions: " + result.total;

        if (!result.data || result.data.length === 0) {
            captionHistoryStatus.textContent =
                "No saved captions found.";
            return;
        }

        result.data.forEach(item => {
            const card = document.createElement("div");
            card.className = "calendar-card";

            const heading = document.createElement("h3");
            heading.textContent = `Caption #${item.id}`;
            card.appendChild(heading);

            [
                "Platform: " + item.platform,
                "Topic: " + item.topic,
                "Brand Tone: " + item.brand_tone,
                "Target Audience: " + item.target_audience,
                "Marketing Goal: " + item.marketing_goal,
                "Created At: " + (
                    item.created_at
                        ? new Date(item.created_at).toLocaleString()
                        : "Not available"
                )
            ].forEach(value => {
                card.appendChild(createParagraph(value));
            });

            const caption = document.createElement("p");
            caption.textContent = item.caption;
            card.appendChild(caption);

            const hashtags = document.createElement("p");
            hashtags.textContent = (item.hashtags || []).join(" ");
            card.appendChild(hashtags);

            const copyButton = document.createElement("button");
            copyButton.textContent = "Copy Caption";

            copyButton.addEventListener("click", async () => {
                try {
                    await navigator.clipboard.writeText(
                        item.caption + "\n\n" +
                        (item.hashtags || []).join(" ")
                    );

                    copyButton.textContent = "Copied!";

                } catch (error) {
                    alert("Unable to copy caption.");
                }
            });

            card.appendChild(copyButton);
            captionHistoryResult.appendChild(card);
        });

    } catch (error) {
        captionHistoryStatus.textContent =
            "Error: " + error.message;
    }
}


// Sentiment History
async function loadSentimentHistory() {
    try {
        const response = await fetch("/api/sentiment/history");
        const result = await response.json();

        if (!response.ok) {
            throw new Error(
                result.detail || "Unable to load sentiment history"
            );
        }

        sentimentHistoryResult.innerHTML = "";

        sentimentHistoryStatus.textContent =
            "Total Sentiment Analyses: " + result.total;

        if (!result.data || result.data.length === 0) {
            sentimentHistoryStatus.textContent =
                "No sentiment analysis history found.";
            return;
        }

        result.data.forEach(item => {
            const card = document.createElement("div");
            card.className = "calendar-card";

            const heading = document.createElement("h3");
            heading.textContent = `Analysis #${item.id}`;
            card.appendChild(heading);

            card.appendChild(
                createParagraph("Customer Comment: " + item.text)
            );

            card.appendChild(
                createParagraph(
                    "Sentiment: " + item.sentiment.toUpperCase()
                )
            );

            card.appendChild(
                createParagraph(
                    "Confidence: " +
                    (Number(item.confidence) * 100).toFixed(2) + "%"
                )
            );

            card.appendChild(
                createParagraph(
                    "Date: " + (
                        item.created_at
                            ? new Date(item.created_at).toLocaleString()
                            : "Not available"
                    )
                )
            );

            sentimentHistoryResult.appendChild(card);
        });

    } catch (error) {
        sentimentHistoryStatus.textContent =
            "Error: " + error.message;
    }
}


// Load all three histories
loadHistory();
loadCaptionHistory();
loadSentimentHistory();