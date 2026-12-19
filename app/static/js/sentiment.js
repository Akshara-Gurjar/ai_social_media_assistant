
const sentimentForm = document.getElementById("sentimentForm");
const batchForm = document.getElementById("batchForm");

function showMessage(element, message) {
    element.textContent = message;
}

function formatSentiment(value) {
    return value.charAt(0).toUpperCase() + value.slice(1);
}

// SINGLE COMMENT ANALYSIS
sentimentForm.addEventListener("submit", async function (event) {
    event.preventDefault();

    const button = document.getElementById("analyzeButton");
    const resultBox = document.getElementById("singleResult");

    const text = document.getElementById("comment").value.trim();

    if (!text) return;

    button.disabled = true;
    button.textContent = "Analyzing...";

    try {
        const response = await fetch("/api/sentiment/predict", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({ text })
        });

        const result = await response.json();

        if (!response.ok) {
            throw new Error(result.detail || "Analysis failed");
        }

        const data = result.data;

        document.getElementById("singleSentiment").textContent =
            "Sentiment: " + formatSentiment(data.sentiment);

        document.getElementById("singleConfidence").textContent =
            "Confidence: " + (data.confidence * 100).toFixed(2) + "%";

        resultBox.hidden = false;

    } catch (error) {
        alert(error.message);
    } finally {
        button.disabled = false;
        button.textContent = "Analyze Sentiment";
    }
});


// BATCH ANALYSIS
batchForm.addEventListener("submit", async function (event) {
    event.preventDefault();

    const button = document.getElementById("batchButton");

    const comments = document.getElementById("batchComments")
        .value.split("\n")
        .map(comment => comment.trim())
        .filter(comment => comment.length >= 2);

    if (comments.length === 0 || comments.length > 100) {
        alert("Enter between 1 and 100 valid comments.");
        return;
    }

    button.disabled = true;
    button.textContent = "Analyzing...";

    try {
        const response = await fetch("/api/sentiment/predict/batch", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({ comments })
        });

        const result = await response.json();

        if (!response.ok) {
            throw new Error(result.detail || "Batch analysis failed");
        }

        const data = result.data;

        document.getElementById("batchSummary").textContent =
            `Total: ${data.total_comments} | Positive: ${data.positive} | Negative: ${data.negative} | Neutral: ${data.neutral}`;

        const container = document.getElementById("batchResults");
        container.replaceChildren();

        data.results.forEach(item => {
            const card = document.createElement("div");

            const comment = document.createElement("p");
            comment.textContent = item.text;

            const sentiment = document.createElement("p");
            sentiment.textContent =
                "Sentiment: " + formatSentiment(item.sentiment);

            const confidence = document.createElement("p");
            confidence.textContent =
                "Confidence: " + (item.confidence * 100).toFixed(2) + "%";

            card.append(comment, sentiment, confidence);
            container.appendChild(card);
        });

        document.getElementById("batchResult").hidden = false;

    } catch (error) {
        alert(error.message);
    } finally {
        button.disabled = false;
        button.textContent = "Analyze All Comments";
    }
});


// LOAD SENTIMENT HISTORY
document.getElementById("historyButton").addEventListener("click", loadHistory);

async function loadHistory() {
    const container = document.getElementById("historyResults");
    const status = document.getElementById("historyStatus");

    showMessage(status, "Loading history...");
    container.replaceChildren();

    try {
        const response = await fetch("/api/sentiment/history");
        const result = await response.json();

        if (!response.ok) {
            throw new Error(result.detail || "Unable to load history");
        }

        showMessage(status, `Total saved predictions: ${result.total}`);

        if (result.data.length === 0) {
            showMessage(status, "No sentiment history available.");
            return;
        }

        result.data.forEach(item => {
            const card = document.createElement("div");

            const comment = document.createElement("p");
            comment.textContent = item.text;

            const sentiment = document.createElement("p");
            sentiment.textContent =
                "Sentiment: " + formatSentiment(item.sentiment);

            const confidence = document.createElement("p");
            confidence.textContent =
                "Confidence: " + (item.confidence * 100).toFixed(2) + "%";

            const date = document.createElement("p");
            date.textContent = "Date: " + (item.created_at || "Not available");

            card.append(comment, sentiment, confidence, date);
            container.appendChild(card);
        });

    } catch (error) {
        showMessage(status, error.message);
    }
}
