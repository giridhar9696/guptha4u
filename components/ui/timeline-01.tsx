"use client"

import Timeline, { type TimelineItem } from "@/components/ui/timeline-01-utils/timeline"
import { Badge } from "@/components/ui/badge"

export default function TimelineBlock01({ items }: { items: TimelineItem[] }) {
  return <section className="story-timeline-block" aria-labelledby="timeline-heading">
    <div className="heritage-timeline-intro" data-story-reveal>
      <Badge variant="outline">Through the years · 1916–1966</Badge>
      <h2 id="timeline-heading">Small beginnings.<br /><em>Lasting chapters.</em></h2>
      <p>Milestones drawn from the Golden Jubilee retrospective, illustrated in black and white.</p>
    </div>
    <Timeline items={items} />
    <div className="heritage-timeline-end" aria-hidden="true" />
  </section>
}
