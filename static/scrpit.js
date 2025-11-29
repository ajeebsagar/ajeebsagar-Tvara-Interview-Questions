const askBtn = document.getElementById("askBtn");
const promptEl = document.getElementById("prompt");
const loader = document.getElementById("loader");
const result = document.getElementById("result");

askBtn.addEventListener("click", async () => {
  const prompt = promptEl.value.trim();
  if (!prompt) {
    result.style.display = "block";
    result.innerText = "Please type a question.";
    return;
  }

  // UI: loading
  askBtn.disabled = true;
  loader.style.display = "block";
  result.style.display = "none";
  result.innerText = "";

  try {
    const res = await fetch("/ask", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ prompt })
    });

    const data = await res.json();

    if (!res.ok) {
      result.innerText = data.error || "Server error";
    } else {
      result.innerText = data.response || "No response";
    }
  } catch (err) {
    result.innerText = "Network error: " + err.message;
  } finally {
    loader.style.display = "none";
    result.style.display = "block";
    askBtn.disabled = false;
  }
});
