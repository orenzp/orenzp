#!/usr/bin/env python3
"""Generate terminal-style SVG panels for orenzp's GitHub profile README."""

from pathlib import Path
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"
LINKS = ASSETS / "links"

ASSETS.mkdir(parents=True, exist_ok=True)
LINKS.mkdir(parents=True, exist_ok=True)

COMMON_STYLE = """
text{font-family:ui-monospace,SFMono-Regular,'JetBrains Mono',Menlo,Consolas,monospace;font-size:14px}
.dim{fill:#8b949e}.cy{fill:#00d9ff}.fg{fill:#c9d1d9}.gr{fill:#3fb950}.wh{fill:#f0fbff}.or{fill:#d97757}.pu{fill:#a78bfa}
@keyframes fadein{from{opacity:0;transform:translateX(-6px)}to{opacity:1;transform:none}}
@keyframes blink{0%,49%{opacity:1}50%,100%{opacity:0}}
@keyframes pulse{0%,100%{opacity:1}50%{opacity:.35}}
@keyframes flow{to{stroke-dashoffset:-24}}
.ln{animation:fadein .35s ease-out both}
.cursor{animation:blink 1.05s step-end infinite}
.dot{animation:pulse 2s ease-in-out infinite}
.flow{stroke-dasharray:6 6;animation:flow 1.2s linear infinite}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
""".strip()

COMMON_DEFS = """
<pattern id="grid" width="40" height="40" patternUnits="userSpaceOnUse"><path d="M40 0H0V40" fill="none" stroke="#00d9ff" stroke-opacity=".06"/></pattern>
<filter id="glow" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="6"/></filter>
<filter id="sglow" x="-20%" y="-60%" width="140%" height="220%"><feGaussianBlur stdDeviation="3"/></filter>
""".strip()


def pill(x: float, y: float, label: str, color: str = "#00d9ff") -> tuple[str, float]:
    """Render a corner-bracketed terminal pill and return (svg_markup, width)."""
    w = round(len(label) * 8.1 + 26, 1)
    svg = (
        f'<rect x="{x}" y="{y}" width="{w}" height="28" fill="{color}" fill-opacity=".07" '
        f'stroke="{color}" stroke-opacity=".55"/>\n'
        f'<path d="M{x} {y+8}V{y}H{x+8}" fill="none" stroke="{color}" stroke-width="2"/>\n'
        f'<text x="{x+13}" y="{y+19}" font-weight="700" fill="{color}" style="font-size:13px">{escape(label)}</text>'
    )
    return svg, w


def panel_wrap(
    title: str,
    desc: str,
    height: int,
    body: str,
    extra_style: str = "",
    extra_defs: str = "",
    is_top: bool = False,
    is_bottom: bool = False,
) -> str:
    y_top = 16 if is_top else 0
    rect_h = height - (16 if is_top else 0) - (16 if is_bottom else 0)
    y_bot = y_top + rect_h

    if is_top:
        glow_path = f"M16 16V{height+40}M864 16V{height+40}M16 16H864"
        border_path = f"M16 16V{height}M864 16V{height}M16 16H864"
        corners = '<path d="M9 34V9H34"/><path d="M846 9H871V34"/>'
    elif is_bottom:
        glow_path = f"M16 -40V{y_bot}M864 -40V{y_bot}M16 {y_bot}H864"
        border_path = f"M16 0V{y_bot}M864 0V{y_bot}M16 {y_bot}H864"
        corners = f'<path d="M9 {y_bot-18}V{y_bot+7}H34"/><path d="M846 {y_bot+7}H871V{y_bot-18}"/>'
    else:
        glow_path = f"M16 -40V{height+40}M864 -40V{height+40}"
        border_path = f"M16 0V{height}M864 0V{height}"
        corners = ""

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="880" height="{height}" viewBox="0 0 880 {height}" role="img" aria-labelledby="t d">
<title id="t">{escape(title)}</title>
<desc id="d">{escape(desc)}</desc>
<style>
{COMMON_STYLE}
{extra_style}
</style>
<defs>
{COMMON_DEFS}
{extra_defs}
</defs>
<path d="{glow_path}" fill="none" stroke="#00d9ff" stroke-width="3" opacity=".55" filter="url(#glow)"/>
<rect x="16" y="{y_top}" width="848" height="{rect_h}" fill="#03040a"/>
<rect x="16" y="{y_top}" width="848" height="{rect_h}" fill="url(#grid)"/>
{body}
<path d="{border_path}" fill="none" stroke="#00d9ff" stroke-width="1.2"/>
<g fill="none" stroke="#00d9ff" stroke-width="2">{corners}</g>
</svg>
"""


def build_header() -> None:
    extra_style = """
@keyframes type{from{width:0}}
@keyframes flicker{0%{opacity:0}10%{opacity:1}14%{opacity:.2}22%{opacity:1}30%{opacity:.4}40%,100%{opacity:1}}
@keyframes gm{0%,92%,100%{transform:translate(0,0)}93%{transform:translate(5px,-1px)}95%{transform:translate(-3px,1px)}97%{transform:translate(2px,0)}}
@keyframes gc{0%,92%,100%{transform:translate(0,0)}93%{transform:translate(-5px,1px)}95%{transform:translate(4px,-1px)}97%{transform:translate(-2px,0)}}
.typing{animation:type .7s steps(8) .25s both}
.name{animation:flicker .85s linear 1.0s both}
.gm{animation:gm 6s linear 2s infinite}.gc{animation:gc 6s linear 2s infinite}
""".strip()

    extra_defs = """
<pattern id="scan" width="4" height="3" patternUnits="userSpaceOnUse"><rect width="4" height="1" fill="#000" fill-opacity=".18"/></pattern>
<filter id="tglow" x="-5%" y="-40%" width="110%" height="180%"><feGaussianBlur stdDeviation="9"/></filter>
<clipPath id="typeclip"><rect class="typing" x="52" y="80" width="160" height="30"/></clipPath>
""".strip()

    body = """
<rect x="16" y="16" width="848" height="34" fill="#00d9ff" fill-opacity=".08"/>
<line x1="16" y1="50" x2="864" y2="50" stroke="#00d9ff" stroke-opacity=".5"/>
<text x="34" y="38" letter-spacing="1" class="cy" style="font-size:12px">SYS://ORENZP // NODE:DEVOPS-CORE</text>
<circle class="dot" cx="624" cy="34" r="4" fill="#3fb950"/>
<circle class="dot" cx="624" cy="34" r="4" fill="#3fb950" filter="url(#sglow)"/>
<text x="844" y="38" letter-spacing="1" class="dim" text-anchor="end" style="font-size:12px">ONLINE · ALL SYSTEMS NOMINAL</text>

<g clip-path="url(#typeclip)"><text x="52" y="102" class="dim"><tspan class="gr">$</tspan> whoami</text></g>

<g class="name" font-weight="800" letter-spacing="3" style="font-size:56px">
  <text x="52" y="172" fill="#00d9ff" opacity=".55" filter="url(#tglow)" style="font-size:56px">OREN ZIPORI</text>
  <g class="gm"><text x="55" y="172" fill="#ff2bd6" opacity=".7" style="font-size:56px">OREN ZIPORI</text></g>
  <g class="gc"><text x="49" y="172" fill="#00d9ff" opacity=".85" style="font-size:56px">OREN ZIPORI</text></g>
  <text x="52" y="172" fill="#f0fbff" style="font-size:56px">OREN ZIPORI</text>
</g>

<g class="ln" style="animation-delay:1.85s"><text class="fg" x="52" y="216"><tspan class="cy">&gt;&gt;</tspan> senior devops engineer @ <tspan class="cy" font-weight="700">AU10TIX</tspan> · ex-AT&amp;T · ex-eToro</text></g>
<g class="ln" style="animation-delay:2.10s"><text class="fg" x="52" y="240"><tspan class="cy">&gt;&gt;</tspan> ex-windows sys-admin (20+ yrs IT) → kubernetes, gitops &amp; cloud automation</text></g>
<g class="ln" style="animation-delay:2.35s"><text class="fg" x="52" y="264"><tspan class="cy">&gt;&gt;</tspan> building <tspan class="gr" font-weight="700">agentic workflows</tspan> · <tspan class="dim">"AI broke it, AI can fix it."</tspan></text></g>

<g class="ln" style="animation-delay:2.65s">
  <text x="52" y="304" class="gr">$</text>
  <rect class="cursor" x="70" y="291" width="10" height="17" fill="#00d9ff"/>
  <rect class="cursor" x="70" y="291" width="10" height="17" fill="#00d9ff" filter="url(#sglow)"/>
</g>
<rect x="16" y="16" width="848" height="324" fill="url(#scan)" pointer-events="none"/>
<line x1="52" y1="339" x2="828" y2="339" stroke="#00d9ff" stroke-opacity=".2" stroke-dasharray="4 4"/>
"""
    svg = panel_wrap(
        "Oren Zipori — Senior DevOps Engineer",
        "Senior DevOps Engineer at AU10TIX. Kubernetes, Terraform, GitOps, and AI Agentic Workflows.",
        340,
        body,
        extra_style=extra_style,
        extra_defs=extra_defs,
        is_top=True,
    )
    (ASSETS / "header.svg").write_text(svg, encoding="utf-8")


def build_link_buttons() -> None:
    def make_half(side: str, label: str, sub: str, accent: str) -> str:
        # Left half: x=16..440; Right half: x=0..424 (so combined 440+440 = 880 with rails at 16 and 864)
        if side == "left":
            rx, rw = 16, 424
            glow_p = "M16 -40V100"
            rail_p = "M16 0V62"
            bx, bw = 52, 376
        else:
            rx, rw = 0, 424
            glow_p = "M424 -40V100"
            rail_p = "M424 0V62"
            bx, bw = 12, 376

        return f"""<svg xmlns="http://www.w3.org/2000/svg" width="440" height="62" viewBox="0 0 440 62" role="img" aria-label="{escape(label)}">
<style>{COMMON_STYLE}</style>
<defs>{COMMON_DEFS}</defs>
<path d="{glow_p}" fill="none" stroke="#00d9ff" stroke-width="3" opacity=".55" filter="url(#glow)"/>
<rect x="{rx}" y="0" width="{rw}" height="62" fill="#03040a"/>
<rect x="{rx}" y="0" width="{rw}" height="62" fill="url(#grid)"/>
<rect x="{bx}" y="12" width="{bw}" height="38" fill="{accent}" fill-opacity=".08" stroke="{accent}" stroke-opacity=".6"/>
<path d="M{bx} 22V12H{bx+10}M{bx+bw-10} 50H{bx+bw}V40" fill="none" stroke="{accent}" stroke-width="2"/>
<text x="{bx+18}" y="36" font-weight="700" fill="{accent}" style="font-size:13px">› {escape(label)}</text>
<text x="{bx+bw-16}" y="36" text-anchor="end" class="dim" style="font-size:12px">{escape(sub)} ↗</text>
<path d="{rail_p}" fill="none" stroke="#00d9ff" stroke-width="1.2"/>
</svg>
"""

    (LINKS / "linkedin.svg").write_text(
        make_half("left", "LINKEDIN", "/in/orenzipori", "#00d9ff"), encoding="utf-8"
    )
    (LINKS / "projects.svg").write_text(
        make_half("right", "SELF-HOSTING LAB", "projects/1", "#3fb950"), encoding="utf-8"
    )


def build_about() -> None:
    body = """
<text x="52" y="34" class="dim"><tspan class="gr">$</tspan> cat /etc/oren/profile.conf</text>

<!-- Left Card: WHO_AM_I -->
<rect x="52" y="52" width="378" height="162" fill="#00d9ff" fill-opacity=".04" stroke="#00d9ff" stroke-opacity=".35"/>
<path d="M52 64V52H64" fill="none" stroke="#00d9ff" stroke-width="2"/>
<text x="68" y="76" class="cy" font-weight="700" style="font-size:13px">// WHO_AM_I</text>
<text x="68" y="102" class="fg" style="font-size:13px">20+ yrs in IT admin &amp; infra leadership</text>
<text x="68" y="122" class="fg" style="font-size:13px">turned <tspan class="wh" font-weight="700">Senior DevOps Engineer</tspan>.</text>
<text x="68" y="150" class="dim" style="font-size:12.5px">Now @ <tspan class="cy">AU10TIX</tspan> · prev <tspan class="fg">AT&amp;T R&amp;D</tspan>, <tspan class="fg">eToro</tspan></text>
<text x="68" y="176" class="dim" style="font-size:12px">4 pillars of DevOps:</text>
<text x="68" y="196" class="gr" style="font-size:12px">Comms · Collab · Automation · Monitoring</text>

<!-- Right Card: MISSION_&_FOCUS -->
<rect x="450" y="52" width="378" height="162" fill="#00d9ff" fill-opacity=".04" stroke="#00d9ff" stroke-opacity=".35"/>
<path d="M450 64V52H462" fill="none" stroke="#00d9ff" stroke-width="2"/>
<text x="466" y="76" class="cy" font-weight="700" style="font-size:13px">// MISSION_AND_FOCUS</text>
<text x="466" y="102" class="fg" style="font-size:13px">Scalable cloud infra &amp; reusable</text>
<text x="466" y="122" class="fg" style="font-size:13px"><tspan class="wh" font-weight="700">Terraform</tspan> modules on <tspan class="cy">Azure &amp; AWS</tspan>.</text>
<text x="466" y="148" class="fg" style="font-size:13px">Kubernetes (<tspan class="cy">EKS/AKS</tspan>) &amp; DevSecOps CI/CD.</text>
<text x="466" y="170" class="fg" style="font-size:13px">GitOps: <tspan class="cy">ArgoCD</tspan> (work) · <tspan class="gr">FluxCD</tspan> (private).</text>
<text x="466" y="196" class="dim" style="font-size:12px">AI-driven agentic workflows &amp; lab builds.</text>

<line x1="52" y1="234" x2="828" y2="234" stroke="#00d9ff" stroke-opacity=".2" stroke-dasharray="4 4"/>
"""
    svg = panel_wrap(
        "About Oren Zipori",
        "20+ years IT to Senior DevOps Engineer at AU10TIX focusing on Terraform, Kubernetes, GitOps, DevSecOps, and agentic workflows.",
        242,
        body,
    )
    (ASSETS / "about.svg").write_text(svg, encoding="utf-8")


def build_ai_workflows() -> None:
    p_claude, w_claude = pill(68, 174, "Claude Code", "#d97757")
    p_agentic, _ = pill(68 + w_claude + 10, 174, "Agentic Workflows", "#00d9ff")

    p_gemini, w_gemini = pill(466, 174, "Google Gemini", "#a78bfa")
    p_agy, _ = pill(466 + w_gemini + 10, 174, "Antigravity", "#00d9ff")

    body = f"""
<text x="52" y="34" class="dim"><tspan class="gr">$</tspan> ./agent-ops --env all --status</text>

<!-- Left Card: Work Environment -->
<rect x="52" y="52" width="378" height="168" fill="#d97757" fill-opacity=".04" stroke="#d97757" stroke-opacity=".45"/>
<path d="M52 64V52H64" fill="none" stroke="#d97757" stroke-width="2"/>
<circle class="dot" cx="412" cy="70" r="3.5" fill="#3fb950"/>
<text x="68" y="75" class="or" font-weight="700" style="font-size:13px">[WORK_ENV] // AGENTIC_WORKFLOWS</text>
<text x="68" y="102" class="fg" style="font-size:13px">Championing &amp; bringing up <tspan class="wh" font-weight="700">agentic</tspan></text>
<text x="68" y="122" class="fg" style="font-size:13px"><tspan class="wh" font-weight="700">workflows</tspan> in the work environment:</text>
<text x="68" y="146" class="dim" style="font-size:12.5px">IaC automation, CI/CD &amp; incident triage.</text>
{p_claude}
{p_agentic}

<!-- Right Card: Personal & Lab -->
<rect x="450" y="52" width="378" height="168" fill="#a78bfa" fill-opacity=".04" stroke="#a78bfa" stroke-opacity=".45"/>
<path d="M450 64V52H462" fill="none" stroke="#a78bfa" stroke-width="2"/>
<circle class="dot" cx="810" cy="70" r="3.5" fill="#3fb950"/>
<text x="466" y="75" class="pu" font-weight="700" style="font-size:13px">[PERSONAL_LAB] // AI_AGENTS</text>
<text x="466" y="102" class="fg" style="font-size:13px">Building with <tspan class="wh" font-weight="700">AI agents</tspan> across</text>
<text x="466" y="122" class="fg" style="font-size:13px">personal projects &amp; homelab ops:</text>
<text x="466" y="146" class="dim" style="font-size:12.5px">Tool prototyping, configs &amp; multi-agent.</text>
{p_gemini}
{p_agy}

<line x1="52" y1="240" x2="828" y2="240" stroke="#00d9ff" stroke-opacity=".2" stroke-dasharray="4 4"/>
"""
    svg = panel_wrap(
        "AI & Agentic Workflows",
        "Work environment: agentic workflows with Claude Code. Personal & Home Lab: Google Gemini and Antigravity.",
        248,
        body,
    )
    (ASSETS / "ai-workflows.svg").write_text(svg, encoding="utf-8")


def build_homelab() -> None:
    body = """
<text x="52" y="34" class="dim"><tspan class="gr">$</tspan> kubectl get topology -n homelab --watch</text>

<!-- Box 1: GitHub & GitOps -->
<rect x="52" y="76" width="196" height="106" fill="#00d9ff" fill-opacity=".05" stroke="#00d9ff" stroke-opacity=".5"/>
<path d="M52 88V76H64" fill="none" stroke="#00d9ff" stroke-width="2"/>
<text x="68" y="100" class="cy" font-weight="700" style="font-size:12px">GITHUB // GITOPS</text>
<text x="68" y="128" class="wh" font-weight="700" style="font-size:13px">Cluster Config</text>
<text x="68" y="148" class="dim" style="font-size:12px">declarative YAML</text>
<text x="68" y="168" class="gr" style="font-size:11.5px">● source of truth</text>

<!-- Flow arrow 1 -->
<line x1="248" y1="129" x2="334" y2="129" stroke="#00d9ff" stroke-width="2" class="flow"/>
<polygon points="334,124 344,129 334,134" fill="#00d9ff"/>
<text x="294" y="118" text-anchor="middle" class="dim" style="font-size:11px">syncs</text>

<!-- Box 2: K8s Cluster + FluxCD -->
<rect x="344" y="58" width="484" height="142" fill="#00d9ff" fill-opacity=".03" stroke="#00d9ff" stroke-opacity=".4" stroke-dasharray="6 3"/>
<text x="360" y="78" class="cy" font-weight="700" style="font-size:12px">HOME_LAB_CLUSTER (K8S // PRIVATE)</text>

<rect x="362" y="92" width="176" height="90" fill="#3fb950" fill-opacity=".06" stroke="#3fb950" stroke-opacity=".6"/>
<path d="M362 104V92H374" fill="none" stroke="#3fb950" stroke-width="2"/>
<text x="378" y="118" class="gr" font-weight="700" style="font-size:13px">FluxCD</text>
<text x="378" y="138" class="fg" style="font-size:12px">Private GitOps</text>
<text x="378" y="164" class="dim" style="font-size:11px">reconcile: 1m</text>

<!-- Flow arrows to Apps -->
<path d="M538 124 H576 V112 H612" fill="none" stroke="#3fb950" stroke-width="1.8" class="flow"/>
<polygon points="612,107 622,112 612,117" fill="#3fb950"/>
<path d="M538 150 H576 V164 H612" fill="none" stroke="#3fb950" stroke-width="1.8" class="flow"/>
<polygon points="612,159 622,164 612,169" fill="#3fb950"/>

<!-- App 1: Home Assistant -->
<rect x="622" y="90" width="188" height="42" fill="#00d9ff" fill-opacity=".07" stroke="#00d9ff" stroke-opacity=".55"/>
<text x="638" y="116" class="wh" font-weight="700" style="font-size:13px">Home Assistant</text>
<circle class="dot" cx="794" cy="111" r="3.5" fill="#3fb950"/>

<!-- App 2: Pi-Hole -->
<rect x="622" y="142" width="188" height="42" fill="#00d9ff" fill-opacity=".07" stroke="#00d9ff" stroke-opacity=".55"/>
<text x="638" y="168" class="wh" font-weight="700" style="font-size:13px">Pi-Hole DNS</text>
<circle class="dot" cx="794" cy="163" r="3.5" fill="#3fb950"/>

<text x="52" y="218" class="dim" style="font-size:12px">// gitops: <tspan class="gr">FluxCD</tspan> for private projects · <tspan class="cy">ArgoCD</tspan> for work environments</text>
<line x1="52" y1="234" x2="828" y2="234" stroke="#00d9ff" stroke-opacity=".2" stroke-dasharray="4 4"/>
"""
    svg = panel_wrap(
        "Home Lab Kubernetes & GitOps Topology",
        "Private projects use FluxCD on a Kubernetes Home Lab cluster (Home Assistant, Pi-Hole); work projects use ArgoCD for GitOps.",
        242,
        body,
    )
    (ASSETS / "homelab.svg").write_text(svg, encoding="utf-8")


def build_stack() -> None:
    rows = [
        ("cloud & infra", [("AWS", "#00d9ff"), ("Azure", "#00d9ff"), ("Terraform", "#00d9ff"), ("Raspberry Pi", "#00d9ff")]),
        ("k8s & ci/cd", [("Kubernetes", "#00d9ff"), ("Docker", "#00d9ff"), ("GitHub Actions", "#00d9ff"), ("Jenkins", "#00d9ff"), ("ArgoCD", "#00d9ff"), ("FluxCD", "#3fb950")]),
        ("ai & agents", [("Claude Code", "#d97757"), ("Google Gemini", "#a78bfa"), ("Antigravity", "#00d9ff")]),
        ("lang & os", [("Linux", "#00d9ff"), ("Bash", "#00d9ff"), ("Python", "#00d9ff"), ("Markdown", "#00d9ff")]),
        ("tools", [("Git", "#00d9ff"), ("VS Code", "#00d9ff"), ("Vim", "#00d9ff"), ("Postman", "#00d9ff")]),
    ]

    parts = ['<text x="52" y="34" class="dim"><tspan class="gr">$</tspan> ls -la /usr/local/stack</text>']
    y = 56
    for idx, (cat, items) in enumerate(rows):
        delay = f"{0.15 + idx * 0.1:.2f}s"
        row_parts = [
            f'<g class="ln" style="animation-delay:{delay}">',
            f'<text x="52" y="{y+19}" class="dim" style="font-size:13px">{escape(cat)}</text>',
            f'<text x="166" y="{y+19}" class="cy" style="font-size:13px">›</text>',
        ]
        x = 186.0
        for label, color in items:
            p_svg, w = pill(x, y, label, color)
            row_parts.append(p_svg)
            x += w + 10
        row_parts.append("</g>")
        parts.append("\n".join(row_parts))
        y += 42

    parts.append(f'<line x1="52" y1="{y+12}" x2="828" y2="{y+12}" stroke="#00d9ff" stroke-opacity=".2" stroke-dasharray="4 4"/>')
    height = y + 20
    svg = panel_wrap(
        "Tech Stack & Tools",
        "Cloud & Infra: AWS, Azure, Terraform, Raspberry Pi. K8s & CI/CD: Kubernetes, Docker, GitHub Actions, Jenkins, FluxCD, Argo. AI & Agents: Claude Code, Google Gemini, Antigravity. Languages & OS: Linux, Bash, Python, Markdown. Tools: Git, VS Code, Vim, Postman.",
        height,
        "\n".join(parts),
    )
    (ASSETS / "stack.svg").write_text(svg, encoding="utf-8")


def build_footer() -> None:
    body = """
<text x="52" y="30" class="dim"><tspan class="gr">$</tspan> exit</text>
<text x="52" y="52" class="dim">connection to <tspan class="cy">orenzp</tspan> closed. <tspan fill="#484f58">// EOF</tspan></text>
"""
    svg = panel_wrap(
        "End of profile",
        "Connection to orenzp closed.",
        80,
        body,
        is_bottom=True,
    )
    (ASSETS / "footer.svg").write_text(svg, encoding="utf-8")


def main() -> None:
    build_header()
    build_link_buttons()
    build_about()
    build_ai_workflows()
    build_homelab()
    build_stack()
    build_footer()
    print(f"Generated SVG panels in {ASSETS}")


if __name__ == "__main__":
    main()
