document.addEventListener('DOMContentLoaded', function () {
    console.log("Slider.js chargé – début du script");

    const slider = document.getElementById('hero-slider');
    if (!slider) {
        console.error("Erreur : #hero-slider non trouvé dans la page");
        return;
    }

    console.log("Slider trouvé – nombre de slides :", slider.children.length);

    let current = 0;
    const slides = slider.children.length;
    if (slides <= 1) {
        console.warn("Seulement 1 slide ou moins – pas d'animation");
        slider.style.transform = 'translateX(0)';
        return;
    }

    // Force le premier slide visible
    slider.style.transition = 'transform 0.8s ease-in-out';
    slider.style.transform = 'translateX(0)';

    function nextSlide() {
        current = (current + 1) % slides;
        slider.style.transform = `translateX(-${current * 100}%)`;
        console.log("Slide changé vers index :", current);
    }

    // Défilement automatique toutes les 5 secondes
    setInterval(nextSlide, 5000);

    // Pour debug : force un changement immédiat après 1 seconde
    setTimeout(() => {
        nextSlide();
        console.log("Changement forcé pour test");
    }, 1000);
});