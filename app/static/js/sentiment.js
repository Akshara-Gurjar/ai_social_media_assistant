
const sentimentForm = document.getElementById("sentimentForm");
const batchForm = document.getElementById("batchForm");

function showMessage(element, message) {
    if (element) {
        element.textContent = message;
    }
}

function formatSentiment(value) {
    if (!value) return "Unknown";

    return value.charAt(0).toUpperCase() + value.slice(1);
}

function getApiData(result) {
    // Supports both direct FastAPI responses and wrapped responses
    return result.data ?? result;
}

function createResultCard(item, includeDate = false) {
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

    if (includeDate) {
        const date = document.createElement("p");
        date.textContent =
            "Date: " + (item.created_at || "Not available");

        card.appendChild(date);
    }

    return card;
}


// SINGLE COMMENT ANALYSIS
if (sentimentForm) {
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

            const data = getApiData(result);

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
}


// BATCH ANALYSIS
if (batchForm) {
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

            const data = getApiData(result);

            document.getElementById("batchSummary").textContent =
                `Total: ${data.total_comments} | Positive: ${data.positive} | Negative: ${data.negative} | Neutral: ${data.neutral}`;

            const container = document.getElementById("batchResults");
            container.replaceChildren();

            data.results.forEach(item => {
                container.appendChild(createResultCard(item));
            });

            document.getElementById("batchResult").hidden = false;

        } catch (error) {
            alert(error.message);
        } finally {
            button.disabled = false;
            button.textContent = "Analyze All Comments";
        }
    });
}


// LOAD SENTIMENT HISTORY
const historyButton = document.getElementById("historyButton");

if (historyButton) {
    historyButton.addEventListener("click", loadHistory);
}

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

        // Actual API response: total_records and results
        const records = result.results ?? result.data ?? [];
        const total = result.total_records ?? result.total ?? records.length;

        showMessage(status, `Total saved predictions: ${total}`);

        if (records.length === 0) {
            showMessage(status, "No sentiment history available.");
            return;
        }

        records.forEach(item => {
            container.appendChild(createResultCard(item, true));
        });

    } catch (error) {
        showMessage(status, error.message);
    }
}


// CSV FILE UPLOAD
const csvUploadForm = document.getElementById("csvUploadForm");

if (csvUploadForm) {
    csvUploadForm.addEventListener("submit", async function (event) {
        event.preventDefault();

        const fileInput = document.getElementById("sentimentCsv");
        const status = document.getElementById("csvUploadStatus");
        const resultsBox = document.getElementById("csvUploadResults");
        const button = document.getElementById("csvUploadButton");

        const file = fileInput.files[0];

        if (!file) {
            status.textContent = "Please choose a CSV file.";
            return;
        }

        if (!file.name.toLowerCase().endsWith(".csv")) {
            status.textContent = "Only .csv files are allowed.";
            return;
        }

        if (file.size > 2 * 1024 * 1024) {
            status.textContent = "File must be 2 MB or smaller.";
            return;
        }

        button.disabled = true;
        button.textContent = "Analyzing CSV...";
        status.textContent = "Uploading and analyzing comments...";

        resultsBox.replaceChildren();
        resultsBox.hidden = true;

        try {
            const formData = new FormData();
            formData.append("file", file);

            const response = await fetch(
                "/api/sentiment/upload-csv",
                {
                    method: "POST",
                    body: formData
                }
            );

            const result = await response.json();

            if (!response.ok) {
                throw new Error(result.detail || "CSV analysis failed.");
            }

            const data = getApiData(result);

            status.textContent =
                `Saved ${data.total_comments} comments. Positive: ${data.positive} | Negative: ${data.negative} | Neutral: ${data.neutral}`;

            data.results.forEach(item => {
                resultsBox.appendChild(createResultCard(item));
            });

            resultsBox.hidden = false;

        } catch (error) {
            status.textContent = error.message;

        } finally {
            button.disabled = false;
            button.textContent = "Analyze CSV";
        }
    });
}
