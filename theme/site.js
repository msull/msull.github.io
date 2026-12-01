// Adds a "Copy" button to every code block.
for (const block of document.querySelectorAll(".prose .highlight")) {
  const code = block.querySelector("pre");
  if (!code || !navigator.clipboard) continue;

  const button = document.createElement("button");
  button.type = "button";
  button.className = "copy";
  button.textContent = "Copy";
  button.addEventListener("click", async () => {
    await navigator.clipboard.writeText(code.innerText.replace(/\n$/, ""));
    button.textContent = "Copied";
    setTimeout(() => (button.textContent = "Copy"), 1500);
  });
  block.append(button);
}
