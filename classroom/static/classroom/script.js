
// DataSphere welcome interaction

document.addEventListener("DOMContentLoaded", function () {

    console.log("Welcome to DataSphere!");

    const moduleCards = document.querySelectorAll(".module-card");

    moduleCards.forEach(function (card) {

        card.addEventListener("mouseenter", function () {
            card.style.cursor = "pointer";
        });

    });

});
