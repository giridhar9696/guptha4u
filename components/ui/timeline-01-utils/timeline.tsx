export type TimelineItem = { title: string; description: string; date: string; image: string }

export default function Timeline({ items }: { items: TimelineItem[] }) {
  return <ol className="heritage-timeline">{items.map(item => <li key={item.date} data-story-reveal>
    <div className="heritage-timeline-date"><span>{item.date}</span></div>
    <div className="heritage-timeline-chapter">
      <figure><img src={item.image} width="800" height="500" loading="lazy" alt={`Illustration: ${item.title}`} /><figcaption>Milestone illustration</figcaption></figure>
      <div><h3>{item.title}</h3><p>{item.description}</p></div>
    </div>
  </li>)}</ol>
}
