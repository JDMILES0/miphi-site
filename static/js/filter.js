document.addEventListener("DOMContentLoaded", () => {
  const buttons = document.querySelectorAll(".filter-btn");
  const cards = document.querySelectorAll(".bookmark-card");

  buttons.forEach((btn) => {
    btn.addEventListener("click", () => {
      const selected = btn.dataset.tag;
      buttons.forEach((b) => b.classList.remove("active"));
      btn.classList.add("active");

      cards.forEach((card) => {
        const tags = (card.dataset.tags || "").split(",");
        if (selected === "all" || tags.includes(selected)) {
          card.style.display = "block";
        } else {
          card.style.display = "none";
        }
      });
    });
  });
});