
const captionForm = document.getElementById("captionForm");
const statusMessage = document.getElementById("statusMessage");
const resultsSection = document.getElementById("resultsSection");
const captionResults = document.getElementById("captionResults");
const generateButton = document.getElementById("generateButton");

let generatedCaptions = [];

captionForm.addEventListener("submit", async function (event) {
    event.preventDefault();

    statusMessage.textContent = "Generating captions...";
    captionResults.innerHTML = "";
    resultsSection.hidden = true;
    generateButton.disabled = true;

    const requestData = {
        platform: document.getElementById("platform").value,
        topic: document.getElementById("topic").value,
        brand_tone: document.getElementById("brandTone").value,
        target_audience: document.getElementById("targetAudience").value,
        marketing_goal: document.getElementById("marketingGoal").value,
        keywords: document.getElementById("keywords").value,
        variations: Number(document.getElementById("variations").value)
    };

    try {
        const response = await fetch("/api/captions/generate", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify(requestData)
        });

        const result = await response.json();

        if (!response.ok) {
            throw new Error(result.detail || "Caption generation failed.");
        }

        generatedCaptions = result.data.captions;
        displayCaptions(requestData, generatedCaptions);

        statusMessage.textContent = "Captions generated successfully!";
        resultsSection.hidden = false;

    } catch (error) {
        statusMessage.textContent = error.message;
    } finally {
        generateButton.disabled = false;
    }
});

function displayCaptions(requestData, captions) {
    captionResults.innerHTML = "";

    captions.forEach((item, index) => {
        const card = document.createElement("div");
        card.className = "caption-card";

        const heading = document.createElement("h3");
        heading.textContent = `Caption Variation ${index + 1}`;

        const editor = document.createElement("textarea");
        editor.className = "caption-editor";
        editor.value = item.caption;
        editor.rows = 5;

        const hashtagText = document.createElement("p");
        hashtagText.textContent = item.hashtags.join(" ");

        const copyButton = document.createElement("button");
        copyButton.type = "button";
        copyButton.textContent = "Copy";
        copyButton.addEventListener("click", async function () {
            try {
                await navigator.clipboard.writeText(
                    editor.value + "\n\n" + item.hashtags.join(" ")
                );
                statusMessage.textContent = "Caption copied successfully!";
            } catch (error) {
                statusMessage.textContent = "Copy failed. Please copy manually.";
            }
        });

        const saveButton = document.createElement("button");
        saveButton.type = "button";
        saveButton.textContent = "Save Draft";

        saveButton.addEventListener("click", async function () {
            saveButton.disabled = true;
            saveButton.textContent = "Saving...";

            try {
                const saveData = {
                    platform: requestData.platform,
                    topic: requestData.topic,
                    brand_tone: requestData.brand_tone,
                    target_audience: requestData.target_audience,
                    marketing_goal: requestData.marketing_goal,
                    caption: editor.value,
                    hashtags: item.hashtags
                };

                const response = await fetch("/api/captions/save", {
                    method: "POST",
                    headers: {
                        "Content-Type": "application/json"
                    },
                    body: JSON.stringify(saveData)
                });

                const result = await response.json();

                if (!response.ok) {
                    throw new Error(result.detail || "Could not save caption.");
                }

                statusMessage.textContent =
                    `Caption saved successfully! ID: ${result.caption_id}`;

                saveButton.textContent = "Saved";

            } catch (error) {
                statusMessage.textContent = error.message;
                saveButton.textContent = "Save Draft";
            } finally {
                saveButton.disabled = false;
            }
        });

        card.appendChild(heading);
        card.appendChild(editor);
        card.appendChild(hashtagText);
        card.appendChild(copyButton);
        card.appendChild(saveButton);

        captionResults.appendChild(card);
    });
}