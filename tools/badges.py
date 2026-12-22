#!/usr/bin/env python3
"""从 GitHub API 拉取真实数据，生成 README 里的动态徽章 SVG。

数据来源：
  - Star 数：/repos/{repo}
  - 下载量：/repos/{repo}/releases 里所有 release 附件的 download_count 之和
  - 最新版本：/repos/{repo}/releases/latest

在 GitHub Actions 里由 .github/workflows/badges.yml 定时运行。
本地运行会自动使用 HTTPS_PROXY 环境变量（如有）。
"""

import html
import json
import os
import ssl
import sys
import urllib.request
from pathlib import Path

REPO = "SumSafe/Roomy-CN"
ROOT = Path(__file__).resolve().parent.parent
BADGES = ROOT / "site" / "assets" / "badges"


def fetch(url):
    headers = {
        "User-Agent": "Roomy-CN-Badges/1.0",
        "Accept": "application/vnd.github+json",
    }
    token = os.environ.get("GITHUB_TOKEN")
    if token:
        headers["Authorization"] = f"Bearer {token}"

    proxy = os.environ.get("HTTPS_PROXY") or os.environ.get("https_proxy")
    if proxy:
        # 本机代理使用自签证书，关闭校验；GitHub Actions 直连不受影响。
        opener = urllib.request.build_opener(
            urllib.request.ProxyHandler({"http": proxy, "https": proxy}),
            urllib.request.HTTPSHandler(context=ssl._create_unverified_context()),
        )
    else:
        opener = urllib.request.build_opener()

    req = urllib.request.Request(url, headers=headers)
    with opener.open(req, timeout=45) as response:
        return json.load(response)


def text_width(text):
    """徽章字号 11px：中文按 11px、ASCII 按 7px 粗估。"""
    return sum(11 if ord(char) > 127 else 7 for char in text)


def badge(label, value, label_color="#18181b", value_color="#f4f4f5",
          label_text="#ffffff", value_text="#333333"):
    label = html.escape(str(label))
    value = html.escape(str(value))
    left = text_width(label) + 12
    right = text_width(value) + 12
    total = left + right
    lx = (left / 2) * 10
    rx = (left + right / 2) * 10
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{total}" height="20" role="img" aria-label="{label}: {value}">
  <title>{label}: {value}</title>
  <linearGradient id="s" x2="0" y2="100%">
    <stop offset="0" stop-color="#bbb" stop-opacity=".1"/>
    <stop offset="1" stop-opacity=".1"/>
  </linearGradient>
  <clipPath id="r"><rect width="{total}" height="20" rx="3"/></clipPath>
  <g clip-path="url(#r)">
    <rect width="{left}" height="20" fill="{label_color}"/>
    <rect x="{left}" width="{right}" height="20" fill="{value_color}"/>
  </g>
  <g fill="{label_text}" text-anchor="middle" font-family="Verdana,Geneva,DejaVu Sans,sans-serif" font-size="110" text-rendering="geometricPrecision">
    <g transform="scale(.1)"><text x="{lx:g}" y="150" fill="#010101" fill-opacity=".3">{label}</text><text x="{lx:g}" y="140">{label}</text></g>
  </g>
  <g fill="{value_text}" text-anchor="middle" font-family="Verdana,Geneva,DejaVu Sans,sans-serif" font-size="110" text-rendering="geometricPrecision">
    <g transform="scale(.1)"><text x="{rx:g}" y="150" fill="#ccc" fill-opacity=".3">{value}</text><text x="{rx:g}" y="140">{value}</text></g>
  </g>
  <rect width="{total}" height="20" fill="url(#s)"/>
</svg>
'''


def write_if_changed(name, content):
    path = BADGES / name
    old = path.read_text(encoding="utf-8") if path.exists() else None
    if old != content:
        path.write_text(content, encoding="utf-8", newline="\n")
        print(f"更新 {name}: {content.splitlines()[0]}")
    else:
        print(f"无变化 {name}")


def main():
    base = f"https://api.github.com/repos/{REPO}"
    repo = fetch(base)
    releases = fetch(f"{base}/releases?per_page=100")
    latest = fetch(f"{base}/releases/latest")

    stars = int(repo["stargazers_count"])
    downloads = sum(
        int(asset["download_count"])
        for release in releases
        for asset in release.get("assets", [])
    )
    version = latest["tag_name"]

    BADGES.mkdir(parents=True, exist_ok=True)
    write_if_changed("stars.svg", badge("Star", f"★ {stars}", value_color="#f4f4f5"))
    write_if_changed("downloads.svg", badge("下载量", f"{downloads}", value_color="#f4f4f5"))
    write_if_changed("release.svg", badge("下载", version, value_color="#f4f4f5"))
    print(f"数据：star={stars} downloads={downloads} version={version}")


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        print(f"生成徽章失败：{exc}", file=sys.stderr)
        sys.exit(1)
