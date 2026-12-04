document.addEventListener("DOMContentLoaded", () => {
  const quizForm = document.getElementById("quiz-form");
  if (quizForm) {
    quizForm.addEventListener("submit", (event) => {
      const unanswered = [...quizForm.querySelectorAll(".panel")].some(
        (panel) => !panel.querySelector('input[type="radio"]:checked')
      );
      if (unanswered) {
        event.preventDefault();
        alert("Please answer every question before submitting.");
      }
    });
  }
});
