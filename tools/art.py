"""Blueprint drawings for each project. Blue strokes use currentColor; red marks use class="red"."""

ART = {
"threatweave": """
<svg viewBox="0 0 480 340" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" aria-hidden="true">
  <g opacity=".55" font-family="IBM Plex Mono, monospace" font-size="11" fill="currentColor" stroke="none">
    <text x="24" y="52">cert  secure-login-paypa1.com</text>
    <text x="24" y="78">cert  docs.example.org</text>
    <text x="24" y="104">cert  m1crosoft-verify.net</text>
    <text x="24" y="130">cert  shop.bakery.in</text>
    <text x="24" y="156">cert  account-update-hdfc.co</text>
    <text x="24" y="182">cert  status.myapp.dev</text>
  </g>
  <path d="M250 40 L300 120 L300 200 L250 280" opacity=".5"/>
  <path d="M300 120 L340 150 L340 170 L300 200" />
  <circle cx="400" cy="110" r="9"/><circle cx="440" cy="170" r="9"/><circle cx="395" cy="232" r="9"/><circle cx="360" cy="170" r="12"/>
  <path d="M368 162 L392 116 M372 170 L431 170 M368 178 L389 225 M408 114 L434 162 M436 179 L402 226"/>
  <path class="red" d="M18 92 C 60 84, 190 86, 214 98 C 222 110, 170 114, 30 112 C 12 110, 10 96, 26 90" stroke-width="2"/>
  <path class="red" d="M18 144 C 80 138, 200 140, 226 150 C 232 162, 170 166, 30 164 C 12 162, 12 148, 26 142" stroke-width="2"/>
  <g font-family="IBM Plex Mono, monospace" font-size="10" fill="currentColor" stroke="none" opacity=".7">
    <text x="344" y="300">shared name server</text>
  </g>
  <path d="M360 286 L362 186" stroke-dasharray="3 5" opacity=".6"/>
</svg>""",

"medstore": """
<svg viewBox="0 0 480 340" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" aria-hidden="true">
  <path d="M70 34 H250 V290 L235 300 L220 290 L205 300 L190 290 L175 300 L160 290 L145 300 L130 290 L115 300 L100 290 L85 300 L70 290 Z"/>
  <g font-family="IBM Plex Mono, monospace" font-size="10.5" fill="currentColor" stroke="none" opacity=".75">
    <text x="86" y="62">Paracetamol 650</text><text x="210" y="62">32.0</text>
    <text x="86" y="86">Azithromycin 500</text><text x="210" y="86">71.5</text>
    <text x="86" y="110">Cetirizine 10</text><text x="210" y="110">18.0</text>
    <text x="86" y="134">Pantoprazole 40</text><text x="210" y="134">54.0</text>
    <text x="86" y="182">CGST 6%</text><text x="210" y="182">10.5</text>
    <text x="86" y="206">SGST 6%</text><text x="210" y="206">10.5</text>
    <text x="86" y="246">Total</text><text x="204" y="246">196.5</text>
  </g>
  <path d="M86 156 H234 M86 224 H234" stroke-dasharray="3 4" opacity=".6"/>
  <rect x="300" y="110" width="132" height="54" rx="27" transform="rotate(-24 366 137)"/>
  <path d="M366 110 V164" transform="rotate(-24 366 137)"/>
  <path d="M318 236 C 340 214, 392 214, 414 236 M334 252 C 350 238, 382 238, 398 252 M352 268 a 14 14 0 0 1 28 0" />
  <circle cx="366" cy="280" r="3" fill="currentColor"/>
  <path class="red" d="M308 296 L424 206" stroke-width="2.4"/>
  <path class="red" d="M196 72 C 194 60, 246 58, 248 70 C 250 82, 200 82, 196 74" stroke-width="2"/>
</svg>""",

"agrisetu-ai": """
<svg viewBox="0 0 480 340" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" aria-hidden="true">
  <path d="M40 120 C 120 80, 200 150, 280 100 S 420 70, 450 110" opacity=".55"/>
  <path d="M40 150 C 120 110, 200 180, 280 130 S 420 100, 450 140" opacity=".7"/>
  <path d="M40 180 C 120 140, 200 210, 280 160 S 420 130, 450 170"/>
  <path d="M40 210 C 120 170, 200 240, 280 190 S 420 160, 450 200" opacity=".7"/>
  <path d="M40 240 C 120 200, 200 270, 280 220 S 420 190, 450 230" opacity=".55"/>
  <path d="M150 60 L150 300 M290 60 L290 300" stroke-dasharray="2 6" opacity=".6"/>
  <g font-family="IBM Plex Mono, monospace" font-size="10" fill="currentColor" stroke="none" opacity=".75">
    <text x="58" y="290">plot A</text><text x="196" y="290">plot B</text><text x="336" y="290">plot C</text>
    <text x="300" y="52">predicted vs actual, 2019–22</text>
  </g>
  <path d="M300 66 L320 64 L340 60 L360 61 L380 56 L400 54 L420 50"/>
  <path class="red" d="M300 70 L320 66 L340 66 L360 58 L380 60 L400 50 L420 54" stroke-width="2" stroke-dasharray="1 0"/>
  <path class="red" d="M168 172 C 166 150, 274 148, 276 172 C 278 196, 170 198, 168 176" stroke-width="2"/>
</svg>""",

"quantlab": """
<svg viewBox="0 0 480 340" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" aria-hidden="true">
  <path d="M40 290 H440 M40 290 V40" opacity=".5"/>
  <g>
    <path d="M70 200 V250 M60 212 h20 v26 h-20 z"/>
    <path d="M110 170 V230 M100 180 h20 v34 h-20 z"/>
    <path d="M150 150 V200 M140 160 h20 v26 h-20 z"/>
    <path d="M190 120 V190 M180 132 h20 v40 h-20 z"/>
    <path d="M230 140 V200 M220 150 h20 v30 h-20 z"/>
    <path d="M270 100 V160 M260 110 h20 v34 h-20 z"/>
    <path d="M310 80 V150 M300 92 h20 v40 h-20 z"/>
  </g>
  <path class="red" d="M300 92 h20 v40 h-20 z" stroke-width="2"/>
  <path d="M40 230 H440" class="red" stroke-dasharray="6 6" stroke-width="1.6"/>
  <g font-family="IBM Plex Mono, monospace" font-size="10" fill="currentColor" stroke="none" opacity=".75">
    <text x="350" y="224">stop-loss</text>
    <text x="356" y="88">order id: q-7f3a</text>
    <text x="356" y="104">sent once</text>
  </g>
  <rect x="380" y="140" width="54" height="54" rx="27"/>
  <path d="M407 152 V168 M394 158 a 16 16 0 1 0 26 0"/>
</svg>""",

"consignly": """
<svg viewBox="0 0 480 340" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" aria-hidden="true">
  <path d="M30 70 H450 M30 150 H450 M30 230 H450 M110 30 V310 M230 30 V310 M350 30 V310" opacity=".25"/>
  <path d="M60 270 C 90 230, 120 240, 150 200 S 210 160, 240 170 S 300 120, 330 110 S 400 80, 420 60" stroke-width="2"/>
  <g fill="var(--paper)">
    <circle cx="60" cy="270" r="6"/><circle cx="104" cy="236" r="6"/><circle cx="150" cy="200" r="6"/>
    <circle cx="196" cy="168" r="6"/><circle cx="240" cy="170" r="6"/><circle cx="288" cy="140" r="6"/>
    <circle cx="330" cy="110" r="6"/><circle cx="378" cy="88" r="6"/><circle cx="420" cy="60" r="6"/>
  </g>
  <g font-family="IBM Plex Mono, monospace" font-size="10" fill="currentColor" stroke="none" opacity=".75">
    <text x="46" y="296">placed</text><text x="392" y="44">delivered</text>
    <text x="250" y="196">nearest agent</text>
  </g>
  <circle class="red" cx="240" cy="170" r="22" stroke-width="2"/>
  <path class="red" d="M120 120 l14 14 m0 -14 l-14 14" stroke-width="2.2"/>
  <g font-family="IBM Plex Mono, monospace" font-size="10" stroke="none" class="red-fill"><text x="96" y="110">GET /orders/abc → 400</text></g>
</svg>""",

"libra": """
<svg viewBox="0 0 480 340" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" aria-hidden="true">
  <path d="M30 290 H450" />
  <rect x="50" y="110" width="34" height="180"/><rect x="88" y="90" width="28" height="200"/>
  <rect x="120" y="130" width="40" height="160"/><rect x="164" y="80" width="30" height="210"/>
  <rect x="198" y="120" width="36" height="170"/><path d="M240 290 L270 106 L298 112 L270 290"/>
  <path d="M60 140 h14 M96 120 h12 M130 160 h20 M172 110 h14 M208 150 h16" opacity=".6"/>
  <rect x="340" y="170" width="90" height="74" rx="6"/>
  <path d="M356 170 V146 a 29 29 0 0 1 58 0 V170"/>
  <circle cx="385" cy="200" r="7"/><path d="M385 207 V224"/>
  <g font-family="IBM Plex Mono, monospace" font-size="10" fill="currentColor" stroke="none" opacity=".75">
    <text x="322" y="272">role: from database</text>
  </g>
  <path class="red" d="M322 92 L448 92" stroke-width="2"/>
  <g font-family="IBM Plex Mono, monospace" font-size="10.5" stroke="none" class="red-fill"><text x="322" y="86">|| "dev-secret"</text></g>
</svg>""",
}
