
document.addEventListener("DOMContentLoaded", () => {
    const menuToggle = document.getElementById("menuToggle");
    const navMenu = document.getElementById("navMenu");
    const navLinks = document.querySelectorAll(".nav-link, .nav-cta");

    // Mobile navigation toggle
    if (menuToggle && navMenu) {
        menuToggle.addEventListener("click", () => {
            const isOpen = navMenu.classList.toggle("active");

            menuToggle.classList.toggle("active", isOpen);
            menuToggle.setAttribute("aria-expanded", String(isOpen));
        });

        // Close menu after selecting a navigation link
        navLinks.forEach((link) => {
            link.addEventListener("click", () => {
                navMenu.classList.remove("active");
                menuToggle.classList.remove("active");
                menuToggle.setAttribute("aria-expanded", "false");
            });
        });

        // Close menu when clicking outside
        document.addEventListener("click", (event) => {
            if (
                !menuToggle.contains(event.target) &&
                !navMenu.contains(event.target)
            ) {
                navMenu.classList.remove("active");
                menuToggle.classList.remove("active");
                menuToggle.setAttribute("aria-expanded", "false");
            }
        });

        // Close menu with Escape key
        document.addEventListener("keydown", (event) => {
            if (event.key === "Escape") {
                navMenu.classList.remove("active");
                menuToggle.classList.remove("active");
                menuToggle.setAttribute("aria-expanded", "false");
                menuToggle.focus();
            }
        });
    }

    // Footer current year is already handled by Django.
    console.log("Portfolio V2 initialized successfully.");
});



/* =========================================
   HOMEPAGE PROJECT SLIDER
========================================= */


/* Homepage project slider */

document.addEventListener("DOMContentLoaded", function () {
    const slider = document.getElementById("projectsSlider");
    const prevButton = document.getElementById("projectPrev");
    const nextButton = document.getElementById("projectNext");

    if (!slider || !prevButton || !nextButton) return;

    function getScrollAmount() {
        const card = slider.querySelector(".project-card");
        if (!card) return slider.clientWidth;

        const gap = parseFloat(getComputedStyle(slider).gap) || 0;
        return card.getBoundingClientRect().width + gap;
    }

    function updateButtons() {
        const maxScroll = slider.scrollWidth - slider.clientWidth;

        prevButton.disabled = slider.scrollLeft <= 2;
        nextButton.disabled = slider.scrollLeft >= maxScroll - 2;
    }

    nextButton.addEventListener("click", function () {
        slider.scrollBy({
            left: getScrollAmount(),
            behavior: "smooth"
        });
    });

    prevButton.addEventListener("click", function () {
        slider.scrollBy({
            left: -getScrollAmount(),
            behavior: "smooth"
        });
    });

    slider.addEventListener("scroll", updateButtons);

    window.addEventListener("resize", updateButtons);

    slider.scrollLeft = 0;
    updateButtons();
});


/* =========================================
   HOMEPAGE CREATIVE WORKS SLIDER
========================================= */

document.addEventListener("DOMContentLoaded", function () {
    const slider = document.getElementById("creativeSlider");
    const prevButton = document.getElementById("creativePrev");
    const nextButton = document.getElementById("creativeNext");

    if (!slider || !prevButton || !nextButton) return;

    function getScrollAmount() {
        const card = slider.querySelector(".home-creative-card");
        if (!card) return slider.clientWidth;

        const gap = parseFloat(getComputedStyle(slider).gap) || 0;

        return card.getBoundingClientRect().width + gap;
    }

    function updateButtons() {
        const maxScroll = slider.scrollWidth - slider.clientWidth;

        prevButton.disabled = slider.scrollLeft <= 2;
        nextButton.disabled = slider.scrollLeft >= maxScroll - 2;
    }

    nextButton.addEventListener("click", function () {
        slider.scrollBy({
            left: getScrollAmount(),
            behavior: "smooth"
        });
    });

    prevButton.addEventListener("click", function () {
        slider.scrollBy({
            left: -getScrollAmount(),
            behavior: "smooth"
        });
    });

    slider.addEventListener("scroll", updateButtons);
    window.addEventListener("resize", updateButtons);

    slider.scrollLeft = 0;
    updateButtons();
});

/* =====================================
   CREATIVE PHOTO LIGHTBOX
===================================== */

document.addEventListener("DOMContentLoaded", () => {

    const lightbox = document.getElementById("photoLightbox");

    if (!lightbox) return;

    const lightboxImage = document.getElementById("lightboxImage");
    const lightboxCaption = document.getElementById("lightboxCaption");
    const lightboxCounter = document.getElementById("lightboxCounter");

    const closeButton = document.getElementById("lightboxClose");
    const prevButton = document.getElementById("lightboxPrev");
    const nextButton = document.getElementById("lightboxNext");

    let currentImages = [];
    let currentIndex = 0;
    let lastFocusedElement = null;

    function showImage(index) {

        if (!currentImages.length) return;

        currentIndex =
            (index + currentImages.length) % currentImages.length;

        const selectedImage = currentImages[currentIndex];

        lightboxImage.src = selectedImage.dataset.image;
        lightboxImage.alt = selectedImage.dataset.caption || "Creative photograph";

        lightboxCaption.textContent =
            selectedImage.dataset.caption || "";

        lightboxCounter.textContent =
            `${currentIndex + 1} / ${currentImages.length}`;
    }

    function openLightbox(clickedImage, gallery) {

        currentImages = Array.from(
            gallery.querySelectorAll(".lightbox-trigger")
        );

        currentIndex = currentImages.indexOf(clickedImage);

        if (currentIndex === -1 || !currentImages.length) return;

        lastFocusedElement = clickedImage;

        showImage(currentIndex);

        lightbox.classList.add("active");
        lightbox.setAttribute("aria-hidden", "false");

        document.body.classList.add("lightbox-open");

        closeButton.focus();
    }

    function closeLightbox() {

        lightbox.classList.remove("active");
        lightbox.setAttribute("aria-hidden", "true");

        document.body.classList.remove("lightbox-open");

        lightboxImage.src = "";

        if (lastFocusedElement) {
            lastFocusedElement.focus();
        }
    }

    // Event delegation: handles visible and hidden gallery images
    document.querySelectorAll(".creative-gallery").forEach(gallery => {

        gallery.addEventListener("click", event => {

            const clickedImage = event.target.closest(".lightbox-trigger");

            if (!clickedImage || !gallery.contains(clickedImage)) return;

            event.preventDefault();

            openLightbox(clickedImage, gallery);
        });

    });

    closeButton.addEventListener("click", closeLightbox);

    prevButton.addEventListener("click", () => {
        showImage(currentIndex - 1);
    });

    nextButton.addEventListener("click", () => {
        showImage(currentIndex + 1);
    });

    lightbox.addEventListener("click", event => {

        if (event.target === lightbox) {
            closeLightbox();
        }

    });

    document.addEventListener("keydown", event => {

        if (!lightbox.classList.contains("active")) return;

        if (event.key === "Escape") {
            closeLightbox();
        }

        if (event.key === "ArrowRight") {
            showImage(currentIndex + 1);
        }

        if (event.key === "ArrowLeft") {
            showImage(currentIndex - 1);
        }

    });

});
