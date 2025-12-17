const input = document.getElementById("search");
input.addEventListener("keyup", search);

function search() {
  let inputVal = input.value.toLowerCase().trim();

  // Select all cards
  const cards = document.querySelectorAll(".col-md-4");

  cards.forEach((card) => {
    //get title inside each card
    let card_title = card.querySelector(".card-header").innerText.toLowerCase();

    //check match
    if (card_title.includes(inputVal)) {
      card.style.display = "block";
    } else {
      card.style.display = "none";
    }
  });
}
