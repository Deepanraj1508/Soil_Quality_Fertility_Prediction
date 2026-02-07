document.getElementById("soilForm").addEventListener("submit", async (e) => {
  e.preventDefault();

  const formData = new FormData(e.target);
  const features = {};
  formData.forEach((value, key) => {
    features[key] = parseFloat(value);
  });

  const resultCard = document.querySelector(".result-card");
  const placeholder = document.getElementById("resultPlaceholder");
  const content = document.getElementById("resultContent");
  const labelDisplay = document.getElementById("predictionLabel");
  const spinner = document.getElementById("loadingSpinner");

  // Reset UI
  placeholder.style.display = "none";
  content.style.display = "none";
  spinner.style.display = "block";

  try {
    const response = await fetch("/predict", {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
      },
      body: JSON.stringify(features),
    });

    if (!response.ok) throw new Error("Prediction failed");

    const data = await response.json();

    // Update Result
    labelDisplay.textContent = data.label;

    // Set Color Class
    labelDisplay.className = "result-label";
    if (data.prediction === 2)
      labelDisplay.classList.add("status-highly-fertile");
    else if (data.prediction === 1)
      labelDisplay.classList.add("status-fertile");
    else labelDisplay.classList.add("status-less-fertile");

    // Show Content
    spinner.style.display = "none";
    content.style.display = "block";
  } catch (error) {
    console.error(error);
    alert("Error getting prediction. Please check your inputs.");
    spinner.style.display = "none";
    placeholder.style.display = "block";
  }
});
