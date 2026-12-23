---
layout: page
title: როგორ არის აწყობილი ეს საიტი
kicker: ეს საიტი
lead: სტატიკური საიტი Markdown ფაილებიდან — უფასო ჰოსტინგით, საკუთარი დომენით და HTTPS-ით.
permalink: /about/
---
{%- assign howto = "" | split: "" -%}
{%- assign urls = "/articles/jekyll/,/blog/2024/posts_online_edit/,/blog/2024/local-jekyll/,/blog/2024/github_hosting/,/blog/2024/ghub_https/,/envi/this-site/" | split: "," -%}
{%- assign everything = site.documents -%}
{%- for u in urls -%}{%- assign d = everything | where: "url", u | first -%}{%- if d -%}{%- assign howto = howto | push: d -%}{%- endif -%}{%- endfor -%}

<section class="about-block">
  <h2 class="about-block__title">ოთხი ნაბიჯი</h2>
  <ol class="about-steps">
    <li class="card"><span class="about-steps__n">01</span><strong class="mt">Markdown</strong><span class="muted">კონტენტი უბრალო ტექსტურ ფაილებშია. Markdown გამარტივებული HTML-ია — ახალი ინფორმაციის დასამატებლად საკმარისია ტექსტური ფაილის დაწერა.</span></li>
    <li class="card"><span class="about-steps__n">02</span><strong class="mt">Jekyll</strong><span class="muted">სტატიკური საიტების პოპულარული გენერატორი Markdown-ს სრულფასოვან HTML-ად თარგმნის.</span></li>
    <li class="card"><span class="about-steps__n">03</span><strong class="mt">GitHub Pages</strong><span class="muted">GitHub-ის უფასო ჰოსტინგი. ცვლილება რეპოზიტორიში — და საიტი ავტომატურად ახლდება.</span></li>
    <li class="card"><span class="about-steps__n">04</span><strong class="mt">din.ge + HTTPS</strong><span class="muted">ჩემი .ge დომენი მიბმულია GitHub-ზე, DNS-ს ვმართავ Cloudflare-ში, SSL/TLS სერტიფიკატი კი ავტომატურია.</span></li>
  </ol>
</section>

<section class="about-block">
  <h2 class="about-block__title">რა ღირს</h2>
  <div class="about-stats">
    <div class="card about-stat"><strong>0 ₾</strong><span>ჰოსტინგი GitHub Pages-ზე</span></div>
    <div class="card about-stat"><strong>∞</strong><span>din.ge-ს ქვედომენები და საიტები</span></div>
    <div class="card about-stat"><strong>HTTPS</strong><span>სერტიფიკატი ავტომატურად, ყველა საიტისთვის</span></div>
    <div class="card about-stat about-stat--accent"><strong>30 ₾</strong><span>წელიწადში — მხოლოდ .ge დომენის საფასური</span></div>
  </div>
</section>

<section class="about-block">
  <h2 class="about-block__title">რატომ სტატიკური საიტი</h2>
  <div class="post-grid">
    <div class="card about-why"><span class="tag mt">სისწრაფე</span><strong class="mt">გვერდი წინასწარ არის აწყობილი</strong><span class="muted">დინამიკური საიტებისგან განსხვავებით, ჩატვირთვა არ არის დამოკიდებული პროგრამის კოდზე, სერვერის სიმძლავრესა და კავშირის ხარისხზე.</span></div>
    <div class="card about-why"><span class="tag mt">სიმარტივე</span><strong class="mt">განახლება კოდში ჩარევის გარეშე</strong><span class="muted">გენერატორი საშუალებას იძლევა, საიტი განაახლო ისე, როგორც დინამიკური საიტების შემთხვევაში — ახალი ტექსტური ფაილით.</span></div>
    <div class="card about-why"><span class="tag mt">ეკონომია</span><strong class="mt">საკმარისია უმრავლესობისთვის</strong><span class="muted">საიტების უმეტესობა სტატიკური საიტის შესაძლებლობებში ეტევა — მინიმალური დანახარჯით, როგორც ფულის, ისე დროის.</span></div>
  </div>
</section>

<section class="about-block">
  <div class="section__head">
    <h2 class="about-block__title">გააკეთეთ თავად</h2>
    <a class="more" href="https://github.com/avtotrainer/step">საიტის კოდი GitHub-ზე →</a>
  </div>
  {% include card-grid.html docs=howto %}
</section>
