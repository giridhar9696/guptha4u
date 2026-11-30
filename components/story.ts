import { gsap } from "gsap"
import { ScrollTrigger } from "gsap/ScrollTrigger"

const story = document.querySelector<HTMLElement>("[data-gupta-story]")
if (story) {
  gsap.registerPlugin(ScrollTrigger)
  const preferences = gsap.matchMedia()
  preferences.add("(prefers-reduced-motion: no-preference)", () => {
    story.querySelectorAll<HTMLElement>("[data-story-reveal]").forEach(element => {
      gsap.from(element, { y: 26, opacity: 0, duration: .95, ease: "power3.out",
        scrollTrigger: { trigger: element, start: "top 88%", once: true }, clearProps: "all" })
    })
    document.fonts.ready.then(() => ScrollTrigger.refresh())
    story.querySelectorAll("img").forEach(img => img.addEventListener("load", () => ScrollTrigger.refresh(), { once: true }))
  })
  window.addEventListener("pagehide", () => preferences.revert(), { once: true })
}
