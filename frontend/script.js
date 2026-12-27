const form = document.getElementById("form");
const result = document.getElementById("result");
const button = form.querySelector("button");

form.addEventListener("submit", async (event) => {
  event.preventDefault();
  if (location.protocol === "file:") {
    result.textContent = "Double-click start.bat instead of opening this file.";
    return;
  }
  button.disabled = true;
  result.textContent = "Checking…";

  try {
    const response = await fetch("/predict", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(Object.fromEntries(new FormData(form))),
    });
    const data = await response.json();
    result.textContent = response.ok
      ? `${data.survived ? "Likely survived" : "Likely did not survive"} (${data.chance}% chance of survival)`
      : data.error;
  } catch {
    result.textContent = "Can’t reach the server. Check that start.bat is still running.";
  } finally {
    button.disabled = false;
  }
});
