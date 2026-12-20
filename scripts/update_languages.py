"""Summarize languages by bytes in public, non-fork, non-archived personal repositories."""
from collections import Counter
from html import escape
import json
from pathlib import Path
import subprocess

def api(path, paginate=False):
    command = ["gh", "api", path]
    if paginate:
        command += ["--paginate", "--slurp"]
    return json.loads(subprocess.check_output(command, text=True))

def main():
    totals = Counter()
    for page in api("users/hasanzaibak/repos?type=owner&per_page=100", paginate=True):
        for repo in page:
            if repo["private"] or repo["fork"] or repo["archived"] or repo["name"] == "hasanzaibak":
                continue
            totals.update(api(f"repos/{repo['full_name']}/languages"))

    languages = totals.most_common()
    total = sum(totals.values())
    palette = {"Python": "#3776ab", "TypeScript": "#3178c6", "CSS": "#a56bdc", "JavaScript": "#edcf50"}
    colors = ["#62d2a2", "#ffac70", "#e487aa", "#9aaed9"]
    height = 118 + 32 * len(languages)
    parts = [f'<svg xmlns="http://www.w3.org/2000/svg" width="760" height="{height}" viewBox="0 0 760 {height}" role="img" aria-labelledby="title desc">',
             '<title id="title">Public repository languages</title>',
             '<desc id="desc">' + escape(", ".join(f"{name}: {size / total:.1%}" for name, size in languages)) + '</desc>',
             f'<rect width="760" height="{height}" rx="12" fill="#102632"/>',
             '<g font-family="Arial, sans-serif" fill="#f0f6fa">',
             '<text x="28" y="35" font-size="23" font-weight="700">Public repository languages</text>',
             '<text x="28" y="60" font-size="14" fill="#b4ccd3">Share of code bytes · active, original public repositories</text>']
    for i, (name, size) in enumerate(languages):
        y = 95 + i * 32
        color = palette.get(name, colors[i % len(colors)])
        parts += [f'<circle cx="35" cy="{y-5}" r="5" fill="{color}"/>',
                  f'<text x="49" y="{y}" font-size="16">{escape(name)}</text>',
                  f'<rect x="205" y="{y-13}" width="410" height="12" rx="6" fill="#294450"/>',
                  f'<rect x="205" y="{y-13}" width="{max(1,410*size/total):.2f}" height="12" rx="6" fill="{color}"/>',
                  f'<text x="728" y="{y}" font-size="16" text-anchor="end">{size/total:.1%}</text>']
    parts.append('</g></svg>')
    Path("languages.svg").write_text("\n".join(parts) + "\n")

if __name__ == "__main__":
    main()
