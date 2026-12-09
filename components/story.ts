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
    const founder = story.querySelector<HTMLElement>(".story-founder")
    if (founder) {
      const portrait = founder.querySelector<HTMLElement>(".story-founder-portrait")
      const image = portrait?.querySelector("img")
      const copy = founder.querySelectorAll<HTMLElement>(".story-founder-copy > *")
      const entrance = gsap.timeline({ scrollTrigger: { trigger: founder, start: "top 82%", once: true } })
      if (portrait && image) {
        entrance.fromTo(portrait, { clipPath: "inset(0 0 100% 0)", opacity: .5 }, { clipPath: "inset(0 0 0% 0)", opacity: 1, duration: 1.1, ease: "power4.out", clearProps: "all" })
          .fromTo(image, { scale: 1.06 }, { scale: 1, duration: 1.2, ease: "power3.out", clearProps: "all" }, 0)
      }
      entrance.fromTo(copy, { y: 24, opacity: 0 }, { y: 0, opacity: 1, duration: .85, stagger: .1, ease: "power3.out", clearProps: "all" }, .18)
    }
    story.querySelectorAll<HTMLElement>("[data-story-reveal]").forEach(element => {
      gsap.from(element, { y: 26, opacity: 0, duration: .95, ease: "power3.out",
        scrollTrigger: { trigger: element, start: "top 88%", once: true }, clearProps: "all" })
    })
    document.fonts.ready.then(() => ScrollTrigger.refresh())
    story.querySelectorAll("img").forEach(img => img.addEventListener("load", () => ScrollTrigger.refresh(), { once: true }))
  })
  window.addEventListener("pagehide", () => preferences.revert(), { once: true })
}
