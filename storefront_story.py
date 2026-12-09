"""Gupta history, paraphrased from the client supplied Golden Jubilee souvenir."""
from html import escape
import json

FILM = 'https://film.sticqr.in/immersive/gupta-brothers'
ASSETS = '/storefront/history'
MESSAGES = (
    ('Dr. S. Radhakrishnan', 'President of India · 9 November 1966',
     'Dear Sri Gupta,\n\nI am glad to know that you are celebrating the Golden Jubilee of your Shop. I send you my best wishes.'),
    ('Prime Minister’s Secretariat', 'H. Y. Sharada Prasad, Deputy Information Adviser to the Prime Minister · 4 October 1966',
     'Dear Sir,\n\nThe Prime Minister thanks you for your letter and sends you her greetings on the occasion of the Golden Jubilee of your enterprise.'),
    ('Mrs. Vijayalakshmi Pandit', 'Message conveyed by her Secretary · 16 November 1966',
     'Dear Sir,\n\nMrs. Pandit sends her warm Congratulations on your Golden Jubilee. She regrets her inability to send an article owing to a number of commitments.'),
    ('V. V. Giri', 'Governor of Mysore · 8 November 1966',
     'Dear Sir,\n\nThank you for your letter of the 20th October. Sri Gupta was a great patriot and he was one of those who first established a good shop for supplying books etc., to boys in Schools and colleges and was a high class Stationer as well. He was a member of the Assembly when I was Minister of the Madras Government. I wish your function success.'),
    ('Prof. K. R. Srinivasa Iyengar', 'Vice-Chancellor, Andhra University · 7 October 1966',
     'Dear Shri Gupta,\n\nI am happy to know that you intend celebrating the Golden Jubilee of your Firm. Your late father, of whom I have vivid recollections, established your firm with much vision, while his services to the freedom movement and his work as a Congress legislator were noteworthy. I am glad the firm is prospering, and maintaining the traditions established by the Founder. With Best wishes,'),
    ('D. Sanjivayya', 'Minister of Industry, Government of India · 11 October 1966',
     'Dear Sri Gupta,\n\nThank you for your letter dated the 30th September, 1966. I am happy to learn that you are celebrating the Golden Jubilee of Gupta Brothers founded by late Shri V. J. Gupta Garu. I wish the celebrations in advance all success. With best wishes,'),
    ('Tenneti Viswanadham', '“A privilege I had not the fortune to have”',
     'I am very happy to know that steps are being taken to celebrate the Golden Jubilee of the creation of my late colleague, friend, guide and fellow political sufferer Sri Vinnakota Jagannadha Gupta. He was also a member of the Constituent Assembly when the Constitution of India was signed, a privilege indeed I had not the fortune to have.\n\nHe was a good master, an affable person and a real friend.\n\nThe shop which he built and expanded was not merely a shop in those days of our freedom struggle; it was also the meeting place of workers, cultured gentlemen and distinguished writers like our late leader and scholar Sri Marepalli Rama Chandra Sastri, Cetti Lakshminarasimham, Ichapurapu Yegnenarayana and Kopparapu Subba Rao. It was also the usual stopping place of the late Sri Vikram Deo Varma, prior to his becoming the Maharajah of Jeypore. In fact it was an institution by itself.\n\nI congratulate his sons and give them my good wishes on the happy occasion of the Golden Jubilee celebration of their institution.'),
)


PHOTO_SIZES = {'family-couple': (1079, 821), 'family-sons': (1045, 560),
               'with-gandhi': (641, 490), 'with-nehru': (311, 462), 'parliament': (437, 320),
               'congress-workers': (340, 248), 'literary-circle': (562, 346), 'social-service': (427, 347)}


def photo(name, caption, css=''):
    width, height = PHOTO_SIZES[name]
    return f'<figure class="story-photo {css}" data-story-reveal><img src="{ASSETS}/{name}.webp" alt="{escape(caption)}" width="{width}" height="{height}" loading="lazy"><figcaption>{escape(caption)}</figcaption></figure>'


def page():
    portraits = (
        ('radhakrishnan', 'Dr. S. Radhakrishnan'),
        ('indira-gandhi', 'Indira Gandhi · greetings conveyed through the Prime Minister’s Secretariat'),
        ('vijayalakshmi-pandit', 'Mrs. Vijayalakshmi Pandit · message conveyed by her Secretary'),
        ('v-v-giri', 'V. V. Giri'),
        ('srinivasa-iyengar', 'Prof. K. R. Srinivasa Iyengar'),
        ('sanjivayya', 'D. Sanjivayya'),
        ('tenneti-viswanadham', 'Tenneti Viswanadham'),
    )
    messages = ''.join('<article class="story-message" data-story-reveal><h3>' + escape(name) + '</h3><p class="story-message-source">' + escape(role) + '</p><blockquote>' + ''.join('<p>' + escape(paragraph) + '</p>' for paragraph in text.split('\n\n')) + f'</blockquote><figure class="story-message-portrait"><img src="{ASSETS}/portraits/{portrait}.webp" alt="{escape(caption)}" width="160" height="190" loading="lazy"><figcaption>{escape(caption)}</figcaption></figure></article>' for (name,role,text),(portrait,caption) in zip(MESSAGES, portraits))
    milestones = (
        ('1916', 'A small beginning', 'Sri V. J. Gupta started a bookshop in Visakhapatnam with a small capital, supported by his brother Sri V. Durgarao of V. R. C. Press.'),
        ('1966', 'The Golden Jubilee', 'The souvenir looked back on fifty years of enterprise and thanked the readers, customers and well-wishers who sustained it.'),
        ('2016', 'A century of Gupta Brothers', 'One hundred years after the bookshop opened, the Gupta name continued through the family’s books, stationery and art stores.'),
    )
    timeline_images = ('01.svg', '07.svg', '08.svg')
    timeline_data = [dict(date=year, title=title, description=body, image=f'{ASSETS}/milestones/{timeline_images[index]}') for index,(year,title,body) in enumerate(milestones)]
    timeline = ''.join(f'<li data-story-reveal><div class="heritage-timeline-date"><span>{escape(item["date"])}</span></div><div class="heritage-timeline-chapter"><figure><img src="{item["image"]}" alt="Illustration: {escape(item["title"])}" width="800" height="500" loading="lazy"><figcaption>Milestone illustration</figcaption></figure><div><h3>{escape(item["title"])}</h3><p>{escape(item["description"])}</p></div></div></li>' for item in timeline_data)
    return f'''
<article class="gupta-story" data-gupta-story>
  <header class="story-hero wrap">
    <p class="story-eyebrow" data-story-reveal>Our story · Visakhapatnam · Since 1916</p>
    <h1 data-story-reveal>A place for ideas.<br><em>A legacy for generations.</em></h1>
    <p class="story-deck" data-story-reveal>From a small bookshop to a name carried through generations, Gupta Brothers’ story belongs to the readers, makers and families who have walked through its doors.</p>
    <a class="story-text-link" href="#story-beginnings">Discover our beginnings ↓</a>
  </header>
  <figure class="story-panorama wrap" data-story-reveal>
    <img src="{ASSETS}/shop-original.webp" alt="Historic Gupta Brothers bookshop with its arched entrance, from the family souvenir" width="657" height="512" fetchpriority="high">
    <figcaption>The original Gupta Brothers shop, as pictured in the Golden Jubilee souvenir.</figcaption>
  </figure>
  <section class="story-founder wrap story-section" id="story-beginnings">
    <figure class="story-founder-portrait"><img src="/storefront/kalam/sri-v-j-gupta.png" alt="Sri V. J Gupta, Ex-M.P, 1889–1963" width="527" height="655" loading="lazy"><figcaption>Sri V. J Gupta, Ex-M.P · 1889–1963</figcaption></figure>
    <div class="story-founder-copy"><p class="story-eyebrow">The founder · 1889–1963</p><h2>Sri Vinnakota<br><em>Jagannatha Gupta</em></h2>
    <p>Sri V. J. Gupta began Gupta Brothers as a small bookshop in Visakhapatnam in 1916. The family’s Golden Jubilee retrospective recalls the modest capital with which he started and the moral and material support of his brother, Sri V. Durgarao of V. R. C. Press. From that beginning, he built a place where readers and students could find books and stationery.</p>
    <p>The shop became part of the city’s intellectual and public life. In his 1966 remembrance, Tenneti Viswanadham described it as a meeting place for freedom workers, cultured visitors and writers, naming Sri Marepalli Rama Chandra Sastri, Cetti Lakshminarasimham, Ichapurapu Yegnenarayana and Kopparapu Subba Rao among those who came through its doors.</p>
    <p>Gupta’s work reached well beyond the counter. The family souvenir portrays him as a writer and social worker and records his associations with Congress colleagues and national leaders. Viswanadham remembered him as a fellow political sufferer and a member of the Constituent Assembly; other Golden Jubilee messages recall his legislative service. After his death in 1963, his family carried the business forward.</p>
    <a class="story-text-link" href="#story-family">Meet the generations ↗</a></div>
  </section>
  <div class="wrap story-section" data-story-timeline>
    <section class="story-timeline-block" aria-labelledby="timeline-heading"><div class="heritage-timeline-intro" data-story-reveal><p class="story-badge story-badge-outline">Through the years · 1916–1966</p><h2 id="timeline-heading">Small beginnings.<br><em>Lasting chapters.</em></h2><p>Milestones drawn from the Golden Jubilee retrospective, illustrated in black and white.</p></div><ol class="heritage-timeline">{timeline}</ol><div class="heritage-timeline-end" aria-hidden="true"></div></section>
  </div>
  <script id="story-timeline-data" type="application/json">{json.dumps(timeline_data, ensure_ascii=False).replace('<', chr(92) + 'u003c')}</script>
  <section class="story-reading-room story-section">
    <div class="wrap" data-story-reveal><p class="story-eyebrow">More than a bookshop</p><h2>A meeting place<br><em>for a city’s ideas.</em></h2>
    <div class="story-columns"><p>The shop grew through books, stationery, textbook distribution and a bookbinding workshop. The retrospective describes English and Telugu S.S.L.C. textbook agencies from around 1930 and a branch in Madras to support distribution. It also recalls encouragement for new writers through publishing Telugu dramas, textbooks and reference works.</p>
    <p>In his Golden Jubilee message, Tenneti Viswanadham remembered the shop as a meeting place for workers, cultured gentlemen and distinguished writers. The souvenir reproduces greetings from the President of India, the Prime Minister’s Secretariat and other public figures. These are historical messages preserved in the family publication.</p></div>
    <p class="story-source-note">Today, this storefront brings Art Store, Stationery and Kalam together under the same Gupta name.</p></div>
  </section>
  <section class="wrap story-section" id="story-family">
    <div data-story-reveal><p class="story-eyebrow">The family behind the name</p><h2>A legacy<br><em>carried forward.</em></h2><p>The family portraits bring together Sri V. J. Gupta, Srimathi V. Mahalakshmamma and the sons who continued the business. In 1961, the books and stationery sections became separate businesses: Sri Gopala Krishna Gupta managed books, while his elder brother Sri Ramam Gupta managed stationery.</p></div>
    <div class="story-photo-pair">{photo('family-couple', 'Sri V. J. Gupta and Srimathi V. Mahalakshmamma')}{photo('family-sons', 'Sri Gupta with his two sons')}</div>
  </section>
  <section class="story-reading-room story-section story-public-life">
    <div class="wrap"><div data-story-reveal><p class="story-eyebrow">Public life and notable visitors</p><h2>Beyond the shop.<br><em>In service of a community.</em></h2><p>The souvenir’s photographs trace Sri Gupta’s public life alongside the story of the store: his association with national leaders, his parliamentary work, Congress colleagues, literary circles and social service. The captions below follow the family publication.</p></div>
    <div class="story-photo-pair">{photo('with-gandhi', 'Sri Gupta with Mahatmajee, as captioned in the souvenir')}{photo('with-nehru', 'Sri Gupta with Panditjee, as captioned in the souvenir')}{photo('parliament', 'Sri Gupta as a parliamentarian')}{photo('congress-workers', 'Sri Gupta with Congress workers')}{photo('literary-circle', 'Sri Gupta as a writer, Kavitha Samithi')}{photo('social-service', 'Sri Gupta as a social worker')}</div></div>
  </section>
  <section class="wrap story-section" id="story-messages">
    <div data-story-reveal><p class="story-eyebrow">Messages for the Golden Jubilee · 1966</p><h2>Remembered<br><em>in their own words.</em></h2><p>The following messages are transcribed in full from the supplied souvenir. They reflect the words and titles recorded at the time; original spelling is retained and printed line breaks are joined for reading.</p></div>
    <div class="story-messages">{messages}</div>
  </section>
  <section class="story-film wrap story-section" data-story-reveal>
    <a href="{FILM}" target="_blank" rel="noopener noreferrer"><img class="story-qr" src="{ASSETS}/immersive-qr.svg" alt="Scan the QR code to watch the Gupta Brothers immersive story" width="328" height="328" loading="lazy"></a>
    <div><p class="story-eyebrow">Step inside the story</p><h2>A century remembered.<br><em>A story to experience.</em></h2><p>Discover the Gupta Brothers immersive film on SticQR.</p><a class="button" href="{FILM}" target="_blank" rel="noopener noreferrer">Watch the Gupta Brothers story ↗</a><p class="story-source-note">Opens the immersive experience on SticQR.</p></div>
  </section>
  <p class="wrap story-source-note">History and archival photographs drawn from the family-supplied Gupta Brothers Golden Jubilee Souvenir, 1916–1966. Historical messages are reproduced in full with attribution. Timeline scenes are illustrations, not documentary photographs. Archival photographs receive a monochrome contrast treatment; faces and historical details are not reconstructed. Portrait sources and credits are listed <a href="{ASSETS}/portrait-credits.txt">here</a>.</p>
</article>'''
