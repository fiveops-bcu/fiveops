"use strict";

document.querySelectorAll(".demo-example").forEach(function (example) {
  const button = example.querySelector(".demo-fill");
  const status = example.querySelector(".demo-feedback");
  const entries = Array.from(example.querySelectorAll("[data-example-target]")).map(function (text) {
    return { field: document.getElementById(text.dataset.exampleTarget), text: text.textContent.trim() };
  });
  if (!button || !status || !entries.length || entries.some(function (entry) { return !entry.field; })) return;
  button.hidden = false;
  button.addEventListener("click", function () {
    let firstFilled = null;
    entries.forEach(function (entry) {
      if (entry.field.value.trim()) return;
      entry.field.value = entry.text;
      if (!firstFilled) firstFilled = entry.field;
    });
    if (!firstFilled) {
      status.textContent = "Your draft is already filled in. Nothing was overwritten.";
      return;
    }
    status.textContent = "Example added to blank fields. Nothing has been sent.";
    firstFilled.focus();
  });
});
