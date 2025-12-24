/* .js files add interaction to your website */
const enterBtn = document.getElementById("enter-btn");
if (enterBtn) {
  enterBtn.addEventListener("click", function () {
    window.location.href = "facts.html";
  });
}

const facts = [
  "You are made of stardust—literally. The elements in your body were forged in stars.",
  "The brain contains more connections than there are stars in the Milky Way.",
  "Meditation can physically reshape your brain’s grey matter in just 8 weeks.",
  "There are more trees on Earth than stars in the galaxy.",
  "Your heart emits an electromagnetic field that can be detected meters away.",
  "Sound doesn’t travel in space—only silence stretches eternally.",
  "A day on Venus is longer than its year.",
  "Every atom in your body is billions of years old.",
  "The universe is not just expanding—it’s accelerating outward.",
  "Black holes can slow down time near their event horizons."
];

const factsBox = document.getElementById("facts-box");
const nextFactBtn = document.getElementById("next-fact");

function showRandomFact() {
  const index = Math.floor(Math.random() * facts.length);
  factsBox.style.opacity = 0;
  setTimeout(() => {
    factsBox.textContent = facts[index];
    factsBox.style.opacity = 1;
  }, 300);
}

nextFactBtn.addEventListener("click", showRandomFact);

// Show the first fact on load
window.onload = showRandomFact;
