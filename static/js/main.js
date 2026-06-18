// main.js — students will add JavaScript here as features are built

document.addEventListener("DOMContentLoaded", function () {
    var trigger = document.getElementById("how-it-works-btn");
    var overlay = document.getElementById("how-it-works-overlay");
    var closeBtn = document.getElementById("how-it-works-close");
    var iframe = document.getElementById("how-it-works-iframe");

    if (!trigger || !overlay || !closeBtn || !iframe) return;

    var videoUrl = "https://www.youtube.com/embed/ndFexNfakf8?autoplay=1";

    function openModal() {
        iframe.src = videoUrl;
        overlay.hidden = false;
    }

    function closeModal() {
        overlay.hidden = true;
        iframe.src = "";
    }

    trigger.addEventListener("click", openModal);
    closeBtn.addEventListener("click", closeModal);

    overlay.addEventListener("click", function (event) {
        if (event.target === overlay) closeModal();
    });

    document.addEventListener("keydown", function (event) {
        if (event.key === "Escape" && !overlay.hidden) closeModal();
    });
});
