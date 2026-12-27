"""Build the GitHub profile. Network access is opt-in via --refresh."""
import argparse
from datetime import date, timedelta
from html import escape
import json
from pathlib import Path

import art
from metrics import PACKAGES, collect, streak
from projects import PROJECTS, SITE, GITHUB

STATS = Path(__file__).with_name("stats.json")
README = art.ROOT / "README.md"
BENCHMARK = "https://github.com/datacontract/datacontract-cli/pull/1863#issuecomment-7418197580"


def picture(slug, url, alt, width="100%"):
    base = f"./assets/profile/{slug}"
    sources = ""
    if width == "100%":
        sources = (f'<source media="(max-width: 620px) and (prefers-color-scheme: dark)" srcset="{base}-small-dark.svg">'
                   f'<source media="(max-width: 620px)" srcset="{base}-small-light.svg">')
    return (f'<a href="{escape(url)}"><picture>{sources}'
            f'<source media="(prefers-color-scheme: dark)" srcset="{base}-dark.svg">'
            f'<img width="{width}" src="{base}-light.svg" alt="{escape(alt)}"></picture></a>')


def grid(cards):
    return '<p align="center">\n'+'\n'.join(cards)+'\n</p>'


def sections(data):
    days = data["github"]["days"]
    first = date.fromisoformat(data["github"]["start"])
    last = first + timedelta(days=364)
    pulls = data["pulls"]
    npm = data["npm"]
    start, end = [date.fromisoformat(npm[k]).strftime("%d %b %Y") for k in ("start", "end")]
    npm_header = (f'**[{len(PACKAGES)} packages](https://www.npmjs.com/~krrishkumar125)** · '
                  f'**{sum(npm["packages"].values()):,} downloads** · {start.replace(" ", "&nbsp;")}&nbsp;–&nbsp;{end.replace(" ", "&nbsp;")}')
    return {
        "intro": picture("intro", SITE+"/",
            "Krrish Kumar, backend and applied AI engineer in Delhi NCR, India. "
            "Co-founder at Parivar AI. Open to work. TypeScript, Node.js, PostgreSQL and Redis."),
        "activity": picture("activity", GITHUB+"?tab=overview",
            f'{first:%d %b %Y} to {last:%d %b %Y} on GitHub. {sum(days):,} contributions on '
            f'{sum(bool(d) for d in days)} active days. The longest streak was {streak(days)} days, shown in orange.'),
        "projects": grid([picture(slug, url, f"{name} — {a} {b} {tech}", 408)
                          for slug, (name, a, b, tech, url) in PROJECTS.items()]),
        "merges": picture("merges", BENCHMARK,
            f'{pulls["merged"]} public pull requests merged in {pulls["repos"]} external repositories. '
            "DataContract CLI #1863, maintainer benchmark on one MAX rule, 1M rows and 50 columns. "
            "Baseline 10.2 s and 970 MB. My PR 1.2 s and 211 MB. With aggregate pushdown 0.5 s and 208 MB."),
        "npm": npm_header + "\n\n" + grid([
            picture("npm-"+name, "https://www.npmjs.com/package/"+name,
                    f'{name} — {purpose}. {npm["packages"][name]:,} downloads in 30 days.', 274)
            for name, purpose in PACKAGES.items()]),
        "timeline": picture("timeline", SITE+"/resume",
            "2022–26 B.Tech in CSE at AKGEC. October 2025 backend intern at Rablo. "
            "December 2025 co-founded Parivar AI. October 2026 first public upstream merge, MikroORM #8527. "
            "December 2026 built Retryproof."),
    }


def render(readme, data):
    for key, content in sections(data).items():
        opening, closing = f"<!-- profile:{key} -->", f"<!-- /profile:{key} -->"
        if readme.count(opening) != 1 or readme.count(closing) != 1 or readme.index(opening) > readme.index(closing):
            raise ValueError(f"Check README markers for {key}")
        readme = readme.split(opening)[0] + opening + "\n" + content + "\n" + closing + readme.split(closing)[1]
    return readme


def graphics(data):
    for dark, theme in [(True, "dark"), (False, "light")]:
        for slug, painter, args in [
            ("intro", art.hero, ()), ("activity", art.activity, (data["github"],)),
            ("merges", art.merge_chart, (data["pulls"],)), ("timeline", art.timeline, ()),
        ]:
            yield f"{slug}-{theme}.svg", painter(dark, *args).svg()
            yield f"{slug}-small-{theme}.svg", art.compact(slug, dark, data).svg()
        for slug, info in PROJECTS.items():
            yield f"{slug}-{theme}.svg", art.project(dark, slug, info).svg()
        for name, purpose in PACKAGES.items():
            counts = data["npm"]["daily"][name]
            yield f"npm-{name}-{theme}.svg", art.package(dark, name, purpose, counts).svg()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--refresh", action="store_true", help="Fetch public GitHub and npm data")
    args = parser.parse_args()
    data = json.loads(STATS.read_text())
    if args.refresh:
        new = collect()
        if new["github"]["start"] < data["github"]["start"] or new["npm"]["end"] < data["npm"]["end"]:
            raise ValueError("Keeping the newer snapshot")
        data = new
    readme = render(README.read_text(), data)
    assets = dict(graphics(data))
    art.OUT.mkdir(parents=True, exist_ok=True)
    for name, svg in assets.items():
        (art.OUT / name).write_text(svg)
    STATS.write_text(json.dumps(data, separators=(",", ":"))+"\n")
    README.write_text(readme)
    print(f"Built {len(assets)} assets, {len(PROJECTS)} projects and {len(PACKAGES)} packages")


if __name__ == "__main__":
    main()
