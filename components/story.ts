import { gsap } from "gsap"
import { ScrollTrigger } from "gsap/ScrollTrigger"
import { createElement } from "react"
import { createRoot } from "react-dom/client"
import { flushSync } from "react-dom"
import TimelineBlock01 from "./ui/timeline-01"

const story = document.querySelector<HTMLElement>("[data-gupta-story]")
if (story) {
  const timeline = story.querySelector<HTMLElement>("[data-story-timeline]")
  const data = document.querySelector("#story-timeline-data")
  if (timeline && data) {
    // Mount synchronously before measuring the chapter reveals.
    flushSync(() => createRoot(timeline).render(createElement(TimelineBlock01, { items: JSON.parse(data.textContent || "[]") })))
  }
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
