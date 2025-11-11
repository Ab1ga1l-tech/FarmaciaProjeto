document.addEventListener("DOMContentLoaded", () => {
  fetch("/alertas")
    .then(res => res.json())
    .then(alertas => {
      const ul = document.getElementById("alertas");
      alertas.forEach(a => {
        const li = document.createElement("li");
        li.textContent = a;
        ul.appendChild(li);
      });
    });
});
