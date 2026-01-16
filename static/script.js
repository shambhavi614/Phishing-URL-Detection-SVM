// Example: Simple fade-in animation for result
document.addEventListener("DOMContentLoaded", () => {
    const result = document.querySelector(".result");
    if(result){
        result.style.opacity = 0;
        setTimeout(() => {
            result.style.transition = "opacity 0.8s ease-in-out";
            result.style.opacity = 1;
        }, 100);
    }
});
