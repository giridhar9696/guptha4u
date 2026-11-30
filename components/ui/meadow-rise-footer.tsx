"use client"

import { useId } from "react"

const ridges = [
  ["#f4e8cb", "#e8d5ac", "M0 256C163 224 242 260 391 229S670 162 860 226S1070 258 1200 212"],
  ["#edd7a3", "#d9bb77", "M0 277C180 209 280 243 410 268S635 282 750 249S1030 178 1200 246"],
  ["#e2c484", "#ccaa61", "M0 305C164 301 270 263 440 272S615 329 822 304S1074 230 1200 271"],
  ["#d8b76c", "#c29b4e", "M0 318C138 278 252 289 407 330S664 345 794 305S1021 291 1200 315"],
  ["#cba453", "#b98f40", "M0 358C212 371 265 331 430 326S658 394 850 357S1030 307 1200 346"],
  ["#c09b51", "#b48b44", "M0 389C202 340 365 357 533 398S752 417 908 378S1080 349 1200 379"],
]

const categories = [
  ["Paints & Mediums", "paints"], ["Brushes & Painting Tools", "brushes"],
  ["Canvas", "canvas"], ["Easels", "easels"],
  ["Drawing & Illustration", "drawing"], ["Papers & Pads", "papers"],
  ["Accessories", "accessories"], ["Brands", "brands"],
]

export default function MeadowRiseFooter({ demoCheckout, department, store }: {
  demoCheckout: boolean
  department: string
  store: { name: string; address: string; phone: string; telephone: string; map: string }
}) {
  const id = useId()
  const savedQuery = department === "art" ? "" : "?department=" + encodeURIComponent(department)
  const columns = [
    { title: "Paint & make", links: categories.slice(0, 4).map(([name, slug]) => [name, "/shop/category/" + slug]) },
    { title: "Draw & design", links: categories.slice(4).map(([name, slug]) => [name, "/shop/category/" + slug]) },
    { title: "The store", links: [["Art catalogue", "/shop/catalogue"], ["Stationery", "/shop/stationery"], ["Kalam", "/shop/kalam"], ["Your account", "/shop/account"],
      ["Wishlist", "/shop/wishlist" + savedQuery], ["Cart", "/shop/cart" + savedQuery], ["Our Story", "/shop/about"],
      ...(demoCheckout ? [["Gupta Privilege", "/shop/privilege"]] : [])] },
  ]
  return (
    <footer className="mrf-root">
      <div className="mrf-hero">
        <svg className="mrf-scene" viewBox="0 0 1200 450" preserveAspectRatio="none" aria-hidden="true">
          <defs>
            <radialGradient id={id + "mist"}>
              <stop stopColor="#fffaf0" stopOpacity=".48" />
              <stop offset="1" stopColor="#fbf6e9" stopOpacity="0" />
            </radialGradient>
            {ridges.map(([lit, shadow], index) => (
              <linearGradient id={id + index} key={lit} x2="0" y2="1" gradientUnits="objectBoundingBox">
                <stop stopColor={lit} /><stop offset="1" stopColor={shadow} />
              </linearGradient>
            ))}
          </defs>
          {ridges.map(([lit, , path], index) => (
            <path key={lit} className="mrf-ridge" style={{ animationDelay: index * 65 + "ms" }}
              d={path + "V450H0Z"} fill={`url(#${id}${index})`} />
          ))}
          <ellipse cx="508" cy="280" rx="500" ry="50" fill={`url(#${id}mist)`} />
        </svg>
        <div className="mrf-intro">
          <h2><span className="sr-only">Gupta since 1916</span><img className="gupta-anniversary" src="/storefront/gupta-centenary.svg" alt="Gupta Brothers celebrating 100 years, 1916–2016" width="320" height="185" /></h2>
          <p>A century of inspiring your next creation.</p>
          {demoCheckout && <a className="button" href="/shop/privilege">Join Gupta Privilege</a>}
        </div>
      </div>
      <div className="wrap mrf-wrap">
        <div className="mrf-grid">
          <div className="mrf-brand">
            <a href="/shop" className="wordmark" aria-label="Gupta Art and Stationery, home">
              <img className="wordmark-logo" src="/storefront/gupta-logo.svg" alt="" width="54" height="65" />
              <div className="gupta-lockup"><span className="gupta-name-line"><b>G</b>UPTA <i>S</i>TATIONERY</span><span className="gupta-amp">&amp;</span><span className="gupta-name-line"><b>GUPTA’S</b> <i>ART STORE</i></span></div>
            </a>
            <p>Art materials and stationery for your workbench.</p>
            <a className="footer-instagram" href="https://www.instagram.com/gupta_artstore/">
              <img src="/storefront/instagram.svg" alt="" width="20" height="20" />
              Follow us on Instagram
            </a>
            <a className="footer-film" href="https://film.sticqr.in/immersive/gupta-brothers" target="_blank" rel="noopener noreferrer">
              <span className="footer-film-images"><img className="footer-film-art" src="/storefront/history/immersive-artwork.png" alt="Gupta Brothers immersive artwork" width="80" height="100" loading="lazy" /><img src="/storefront/history/immersive-qr.svg" alt="Scan to open the Gupta Brothers immersive film" width="120" height="120" loading="lazy" /></span>
              <strong>Scan to discover Gupta Brothers</strong><span>Watch our story ↗</span>
            </a>
            {store.name && <address className="footer-location">
              <strong>{store.name}</strong>
              <span>{store.address}</span>
              <a href={store.telephone}>{store.phone}</a>
              <a href={store.map}>Get directions</a>
            </address>}
          </div>
          <nav className="mrf-cols" aria-label="Footer">
            {columns.map(({ title, links }) => (
              <div key={title}>
                <h3>{title}</h3>
                <ul>{links.map(([name, href]) => <li key={href}><a href={href}>{name}</a></li>)}</ul>
              </div>
            ))}
          </nav>
        </div>
        <div className="mrf-bottom">
          <p>© {new Date().getFullYear()} Gupta Art and Stationery</p>
          <a href="/shop/privacy">Privacy policy</a>
          <a href="/shop/refunds">Refund policy</a>
        </div>
      </div>
    </footer>
  )
}
