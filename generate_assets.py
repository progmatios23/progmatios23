"""Gera os SVGs do README do perfil (banner claro/escuro e divisor).

Sem dependencia externa: `python3 generate_assets.py` reescreve imgs/*.svg.
Paleta: grafite #0B0F14, papel #F5F2EA, verde-petroleo #1F6F6B, dourado #C8A96A.
O banner e desenhado em 560x220 para o texto continuar legivel a 360 px.
"""

from pathlib import Path

OUT = Path(__file__).parent / "imgs"
OUT.mkdir(exist_ok=True)

FONT = (
    "-apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, "
    "Helvetica, Arial, sans-serif"
)


def banner(dark: bool) -> str:
    bg = "#0B0F14" if dark else "#F5F2EA"
    ink = "#F5F2EA" if dark else "#0B0F14"
    grid = "#F5F2EA" if dark else "#0B0F14"
    teal = "#1F6F6B"
    tag = "#C8A96A" if dark else "#1F6F6B"
    gold = "#C8A96A"

    vertical = "".join(
        f'<line x1="{x}" y1="0" x2="{x}" y2="220"/>' for x in range(0, 561, 40)
    )
    horizontal = "".join(
        f'<line x1="0" y1="{y}" x2="560" y2="{y}"/>' for y in range(0, 221, 40)
    )
    dots = "".join(
        f'<circle cx="{x}" cy="{y}" r="1.6"/>'
        for y in range(140, 217, 20)
        for x in range(440, 561, 20)
    )

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="560" height="220" viewBox="0 0 560 220" role="img" aria-label="progmatios23, sites, automacoes e integracoes">
  <title>progmatios23 — sites, automações e integrações</title>
  <defs>
    <clipPath id="right"><rect x="420" y="0" width="140" height="220"/></clipPath>
  </defs>
  <rect width="560" height="220" fill="{bg}"/>
  <g stroke="{grid}" stroke-width="1" opacity="0.05">
    {vertical}
    {horizontal}
  </g>
  <g clip-path="url(#right)" fill="none">
    <circle cx="492" cy="46" r="104" stroke="{gold}" stroke-width="1.2" opacity="0.55"/>
    <circle cx="492" cy="46" r="72" stroke="{teal}" stroke-width="1.2" opacity="0.6"/>
    <line x1="492" y1="46" x2="492" y2="164" stroke="{ink}" stroke-width="1" opacity="0.18"/>
    <g fill="{teal}" opacity="0.5">{dots}</g>
  </g>
  <line x1="420" y1="0" x2="420" y2="220" stroke="{ink}" stroke-width="1" opacity="0.14"/>
  <text x="40" y="58" font-family="{FONT}" font-size="10" font-weight="600" letter-spacing="2.6" fill="{tag}">FREELANCE</text>
  <text x="40" y="120" font-family="{FONT}" font-size="46" font-weight="700" letter-spacing="-1.2" fill="{ink}">progmatios23</text>
  <text x="40" y="156" font-family="{FONT}" font-size="22" font-weight="400" fill="{tag}">sites, automações e integrações</text>
  <rect x="40" y="180" width="36" height="2" fill="{gold}"/>
  <line x1="88" y1="181" x2="392" y2="181" stroke="{ink}" stroke-width="1" opacity="0.18"/>
</svg>
"""


def divider() -> str:
    return """<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="16" viewBox="0 0 1200 16" role="presentation">
  <line x1="0" y1="8" x2="1200" y2="8" stroke="#1F6F6B" stroke-width="1" opacity="0.28"/>
  <circle cx="5" cy="8" r="3.2" fill="#C8A96A"/>
  <g fill="#1F6F6B" opacity="0.45">
    <circle cx="1152" cy="8" r="2"/>
    <circle cx="1170" cy="8" r="2"/>
    <circle cx="1188" cy="8" r="2"/>
  </g>
</svg>
"""


(OUT / "banner-light.svg").write_text(banner(dark=False), encoding="utf-8")
(OUT / "banner-dark.svg").write_text(banner(dark=True), encoding="utf-8")
(OUT / "divider.svg").write_text(divider(), encoding="utf-8")
print("imgs/banner-light.svg, imgs/banner-dark.svg, imgs/divider.svg")
