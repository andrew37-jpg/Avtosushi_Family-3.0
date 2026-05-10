gsap.from(".hero-title", {
    y: 100,
    opacity: 0,
    duration: 1.2
})

gsap.from(".hero-subtitle", {
    y: 50,
    opacity: 0,
    duration: 1.4
})

gsap.from(".hero-btn", {
    scale: 0,
    opacity: 0,
    duration: 1
})

gsap.from(".card", {
    scrollTrigger: ".card",
    y: 50,
    opacity: 0,
    stagger: 0.1,
    duration: 1
})