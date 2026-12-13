import argparse
from hashlib import file_digest, sha256
from html import escape
from html.parser import HTMLParser
import json
import os
from pathlib import Path
import re
import struct
import sys
from urllib.parse import quote, unquote, urlsplit, urlunsplit
from xml.etree import ElementTree


ROOT = Path(__file__).resolve().parent
CONTENT = ROOT / "content"
CV = Path("files/CV_GiapHuyHoang_DA.pdf")
PROJECT_KEYS = (
    "title", "headline", "slug", "order", "role", "period", "scope", "ai", "result",
    "card_role", "thumb", "thumb_alt", "figures",
)
SECTION_IDS = ("bai-toan", "cach-lam", "ket-qua", "bang-chung", "gioi-han")
RELATED_ID = "du-an-lien-quan"
PRIVATE_REPO = "/huyhoang123ct-cloud/credit-risk-scorecard-home-credit"
STRINGS = {
    "vi": {
        "sections": ("Bài toán", "Cách làm", "Kết quả", "Bằng chứng", "Giới hạn và hướng học tiếp"),
        "skip": "Bỏ qua tới nội dung", "nav": "Điều hướng chính", "language": "Ngôn ngữ",
        "projects": "Dự án", "skills_label": "Kỹ năng", "contact": "Liên hệ",
        "nav_ai": "Cách làm việc", "cv_label": "Tải CV", "source_label": "Nguồn",
        "related": "Dự án liên quan",
        "bank_group": "Ngân hàng và fintech", "upbase_group": "Công việc tại UpBase · 09–12/2026",
        "role_label": "Vai trò", "period_label": "Thời gian", "scope_label": "Phạm vi",
        "tools_label": "Công cụ", "toc": "Mục lục", "ai_label": "Công cụ AI.",
        "lesson_label": "Điều tôi học được.", "table_label": "Bảng dữ liệu",
        "stats_label": "Số liệu nổi bật", "fullscreen": "Mở toàn màn hình",
        "more_evidence": "Xem thêm bằng chứng ({count} hình)", "before": "Trước", "after": "Sau",
        "footer": "© 2026 {name}", "site_title": "{name} – Business Analyst",
        "project_title": "{title} – {name}",
        "lightbox": {"title": "Ảnh phóng to", "close": "Đóng", "zoom": "Kích thước gốc",
                     "previous": "Ảnh trước", "next": "Ảnh sau"},
    },
    "en": {
        "sections": ("Problem", "Approach", "Results", "Evidence", "Limits and next steps"),
        "skip": "Skip to content", "nav": "Main navigation", "language": "Language",
        "projects": "Projects", "skills_label": "Skills", "contact": "Contact",
        "nav_ai": "How I work", "cv_label": "Download CV", "source_label": "Source",
        "related": "Related projects",
        "bank_group": "Banking and fintech", "upbase_group": "Work at UpBase · Sep–Dec 2026",
        "role_label": "Role", "period_label": "Period", "scope_label": "Scope",
        "tools_label": "Tools", "toc": "Contents", "ai_label": "AI tools.",
        "lesson_label": "What I learned.", "table_label": "Data table",
        "stats_label": "Key figures", "fullscreen": "Open full screen",
        "more_evidence": "More evidence ({count} images)", "before": "Before", "after": "After",
        "footer": "© 2026 {name}", "site_title": "{name} – Business Analyst",
        "project_title": "{title} – {name}",
        "pending": "The English homepage is being prepared.",
        "lightbox": {"title": "Enlarged image", "close": "Close", "zoom": "Actual size",
                     "previous": "Previous image", "next": "Next image"},
    },
}
OLD_PROJECT_SECTIONS = {
    "vi": {
        "Tóm tắt": "Bài toán", "Tóm tắt 30 giây": "Bài toán", "Bối cảnh": "Bài toán",
        "Cách tiếp cận": "Cách làm", "Cách tôi làm": "Cách làm",
        "Kết quả và sản phẩm": "Kết quả",
        "Bài học và hướng học tiếp": "Giới hạn và hướng học tiếp",
        "Điều tôi học được": "Giới hạn và hướng học tiếp",
    },
    "en": {"Summary": "Problem", "Context": "Problem", "Lessons and next steps": "Limits and next steps"},
}
OLD_SUMMARIES = {"Tóm tắt", "Tóm tắt 30 giây", "Summary"}
PROJECT_GROUPS = {"ngan-hang": "bank_group", "fintech": "bank_group", "upbase": "upbase_group"}
SELF_PRAISE = {
    "vi": re.compile(
        r"\b(?:trọn vẹn|đầy đủ|xuất sắc|thành thạo|vượt trội|hiệu quả cao|đột phá)\b",
        re.IGNORECASE,
    ),
    "en": re.compile(
        r"\b(?:excellent|outstanding|expert|proficient|world[- ]class|cutting[- ]edge|"
        r"seamless|robust|passionate|highly skilled|exceptional|best[- ]in[- ]class)\b", re.IGNORECASE,
    ),
}
EXPERT_TONE = {
    "vi": re.compile(r"\b(?:thiết kế quy trình|tối ưu|toàn diện|chuyên sâu|dẫn dắt|làm chủ)\b", re.IGNORECASE),
    "en": re.compile(
        r"\b(?:optimiz\w*|comprehensive|in-depth|spearhead\w*|leverag(?:ed|ing)|end-to-end|designed the process)\b",
        re.IGNORECASE,
    ),
}
AI_PRODUCT_PHRASES = {
    "vi": ("gợi ý khớp bằng AI", "gợi ý AI", "ngưỡng tin cậy của AI"),
    "en": ("AI match suggestion", "AI suggestion", "AI matching", "AI confidence"),
}
AI_TERMS = re.compile(r"\b(?:AI|(?i:agents?|Claude|Codex))\b")
INTERNAL_CODE = re.compile(r"\b(MS|TĐ|FR|BR|US|TC|NFR|KPI)-?\d+\b")
PHONE = re.compile(r"(?<![\w+])(?:\+84|0)(?:[ .\u00a0-]*\d){9,10}(?![ .\u00a0-]*\d)")
LINK = r"\[([^\]\n]+)\]\(([^\s)]+(?:\([^()\n]*\)[^\s)]*)*)\)"
IMAGE = re.compile("!" + LINK)
INLINE = re.compile(r"\*\*(.+?)\*\*|(?<!!)" + LINK)
LIST_ITEM = re.compile(r"^(-|\d+\.)\s+(.+)$")
TABLE_SEPARATOR = re.compile(r":?-{3,}:?")
NUMERIC_CELL = re.compile(r"[+−-]?\d+(?:[., \u00a0]\d+)*\s*%?")
CODE_FENCE = re.compile(r"```([a-zA-Z0-9_-]*)")
CODE_BLOCK = re.compile(r"(?ms)^[^\S\n]*```[a-zA-Z0-9_-]*[^\S\n]*\n.*?(?:^[^\S\n]*```[^\S\n]*$|\Z)")
SLOT = re.compile(r"\{\{ (\w+) \}\}")
SLUG = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*")


class FrontMatterError(ValueError):
    pass


def display_path(path):
    return path.relative_to(ROOT) if path.is_relative_to(ROOT) else path


def read_content(path):
    lines = path.read_text(encoding="utf-8-sig").splitlines()
    if not lines or lines[0] != "---" or "---" not in lines[1:]:
        raise FrontMatterError(f"{display_path(path)}: thiếu dòng phân cách ---")
    end = lines.index("---", 1)
    data = {}
    for number, line in enumerate(lines[1:end], start=2):
        key, colon, value = line.partition(":")
        if not colon or not re.fullmatch(r"[a-z][a-z_0-9]*", key) or key in data:
            raise FrontMatterError(f"{display_path(path)}:{number}: sai cú pháp front matter")
        data[key] = value.strip()
    return data, lines[end + 1:]


def fill(template, **values):
    return SLOT.sub(lambda match: values[match[1]], template)


# Khoảng tháng không được bẻ dòng: (05–07/2026), 09–12/2026, May–Jul 2026
MONTH_RANGE = re.compile(r"\(?(?:\d{2}–\d{2}/\d{4}|[A-Z][a-z]{2}–[A-Z][a-z]{2} \d{4})\)?")


def keep_ranges(html_text):
    return MONTH_RANGE.sub(lambda m: f'<span class="nowrap">{m.group()}</span>', html_text)


def split_field(value):
    return [item.strip() for item in value.split("|") if item.strip()]


def sections(lines):
    title, block = "", []
    in_code = False
    for line in lines:
        marker = line.strip()
        if (in_code and marker == "```") or (not in_code and CODE_FENCE.fullmatch(marker)):
            in_code = not in_code
            block.append(line)
        elif not in_code and line.startswith("## "):
            if title or any(block):
                yield title, block
            title, block = line[3:].strip(), []
        else:
            block.append(line)
    if title or any(block):
        yield title, block


class Page:
    def __init__(self, source, output, outputs, output_root, warnings, lang):
        self.source = display_path(source)
        self.output = output
        self.outputs = outputs
        self.output_root = output_root
        self.warnings = warnings
        self.lang = lang
        self.ui = STRINGS[lang]
        self.prefix = Path("en") if lang == "en" else Path()
        self.alternate = self.prefix / "index.html"

    def path(self, output):
        target = (self.output_root if output in self.outputs else ROOT) / output
        relative = os.path.relpath(target, self.output_root / self.output.parent)
        return quote(Path(relative).as_posix(), safe="/")

    def warn(self, message):
        warning = f"{self.source}: {message}"
        if warning not in self.warnings:
            self.warnings.append(warning)

    def link(self, value, *, local_only=False):
        try:
            url = urlsplit(value)
        except ValueError:
            self.warn(f"đường dẫn không hợp lệ: {value}")
            return "#", None
        if local_only and (url.scheme or url.netloc or not url.path):
            self.warn(f"khung nhúng phải trỏ đến file trong portfolio: {value}")
            return "#", None
        if url.scheme or url.netloc:
            if url.scheme.lower() in {"https", "http", "mailto"} or (not url.scheme and url.netloc):
                return escape(value), None
            self.warn(f"đường dẫn không hợp lệ: {value}")
            return "#", None
        if not url.path:
            return escape(value), None

        path = unquote(url.path).replace("\\", "/")
        relative_path = Path(path.lstrip("/"))
        if self.lang == "en" and not path.startswith(("./", "../")) and (
            relative_path == Path("index.html") or relative_path.parts[:1] == ("du-an",)
        ):
            translated = self.prefix / relative_path
            if translated in self.outputs or translated / "index.html" in self.outputs:
                path = translated.as_posix()
        base = self.output.parent if path.startswith(("./", "../")) else Path()
        target = (ROOT / base / path.lstrip("/")).resolve()
        try:
            relative = target.relative_to(ROOT)
        except ValueError:
            self.warn(f"đường dẫn nằm ngoài portfolio: {value}")
            return "#", None
        index = relative / "index.html"
        if index in self.outputs or (target.is_dir() and (target / "index.html").is_file()):
            relative = index
            target = ROOT / relative
        if relative not in self.outputs and not target.is_file():
            self.warn(f"không tìm thấy file: {value}")
            target = None
        local_url = self.path(relative)
        return escape(urlunsplit(("", "", local_url, url.query, url.fragment))), target

    def inline(self, value):
        parts = []
        cursor = 0
        for match in INLINE.finditer(value):
            parts.append(escape(value[cursor:match.start()]))
            bold, label, url = match.groups()
            if bold is not None:
                parts.append(f"<strong>{self.inline(bold)}</strong>")
            else:
                href, _ = self.link(url)
                parts.append(f'<a href="{href}">{self.inline(label)}</a>')
            cursor = match.end()
        parts.append(escape(value[cursor:]))
        return "".join(parts)

    def image_size(self, target, url):
        if not target:
            return None
        suffix = target.suffix.lower()
        if suffix == ".png":
            with target.open("rb") as image:
                header = image.read(24)
            if len(header) == 24 and header[:8] == b"\x89PNG\r\n\x1a\n" and header[12:16] == b"IHDR":
                return struct.unpack(">II", header[16:24])
            self.warn(f"không đọc được kích thước PNG: {url}")
        elif suffix == ".svg":
            try:
                view_box = ElementTree.parse(target).getroot().get("viewBox", "").strip()
                _, _, width, height = map(float, re.split(r"[\s,]+", view_box))
                if 0 < width < float("inf") and 0 < height < float("inf"):
                    return max(1, round(width)), max(1, round(height))
            except (ElementTree.ParseError, ValueError):
                pass
        return None

    def image_source(self, url):
        href, target = self.link(url)
        return href, self.image_size(target, url)

    def figure(self, match, label="", *, plain_caption=False, source=None, aspect_ratio=""):
        caption, url = match.groups()
        href, size = source if source is not None else self.image_source(url)
        dimensions = image_dimensions(size)
        figure_class = ' class="portrait"' if size and size[1] > size[0] else ""
        if label:
            caption = re.sub(rf"^(?:{self.ui['before']}|{self.ui['after']}):\s*", "", caption,
                             flags=re.IGNORECASE)
        if (self.lang == "vi" and caption.lstrip().startswith("Tôi ")
                or self.lang == "en" and caption.lstrip().startswith("I ")):
            self.warn('chú thích ảnh không bắt đầu bằng "Tôi"')
        if len(match[1]) > 140:
            self.warn("chú thích ảnh dài quá 140 ký tự")
        badge = ""
        if label:
            badge = f'<strong class="comparison-label">{label}:</strong> '
        description = f"{label}: {caption}" if label else caption
        caption_html = escape(caption) if label or plain_caption else self.inline(caption)
        return (
            f'<figure{figure_class}><a href="{href}"{aspect_ratio}><img src="{href}" loading="lazy"{dimensions} '
            f'alt="{escape(description)}"></a><figcaption>{badge}{caption_html}</figcaption></figure>'
        )

    def compare(self, lines):
        images = [IMAGE.fullmatch(line.strip()) for line in lines if line.strip()]
        if len(images) != 2 or not all(images):
            self.warn("khối trước/sau cần đúng 2 dòng ảnh")
            return self.markdown(lines)
        sources = [self.image_source(image[2]) for image in images]
        sizes = [size for _, size in sources if size]
        width, height = min(sizes, key=lambda size: size[0] / size[1], default=(8, 5))
        aspect_ratio = f' style="aspect-ratio: {width} / {height}"'
        figures = []
        for image, source, label in zip(images, sources, (self.ui["before"], self.ui["after"])):
            if not image[1].startswith(label + ":"):
                self.warn(f'chú thích ảnh trong cặp phải bắt đầu bằng "{label}:"')
            figures.append(self.figure(image, label, source=source, aspect_ratio=aspect_ratio))
        return f'<div class="image-grid comparison-grid" data-lightbox-group>{"".join(figures)}</div>'

    def embed(self, line):
        title, equals, path = line.removeprefix(":::nhung").strip().partition("=")
        if not equals or not title.strip() or not path.strip():
            self.warn("khung nhúng sai định dạng")
            return ""
        href, _ = self.link(path.strip(), local_only=True)
        if href == "#":
            return ""
        return (
            f'<div class="embed"><iframe src="{href}" loading="lazy" title="{escape(title.strip())}"></iframe>'
            f'<a class="btn btn-ghost" href="{href}" target="_blank" rel="noopener">'
            f'{self.ui["fullscreen"]}</a></div>'
        )

    def markdown(self, lines, *, evidence=False, downloads=""):
        rendered = []
        paragraph = []
        images = []
        visible = 0
        index = 0

        def flush_paragraph():
            if paragraph:
                rendered.append(f'<p>{self.inline(" ".join(paragraph))}</p>')
                paragraph.clear()

        while index < len(lines):
            line = lines[index].strip()
            fence = CODE_FENCE.fullmatch(line)
            image = IMAGE.fullmatch(line) if evidence else None
            if image:
                flush_paragraph()
                images.append(image)
                index += 1
                continue
            if evidence and line and images:
                visible += len(images)
                rendered.append(self.evidence_grid(images))
                images.clear()
            if not line:
                flush_paragraph()
            elif fence or line == ":::truoc-sau" or (evidence and line == ":::xem-them"):
                flush_paragraph()
                closing = "```" if fence else ":::"
                end = index + 1
                while end < len(lines) and lines[end].strip() != closing:
                    end += 1
                if end == len(lines):
                    self.warn(f"thiếu dòng đóng {closing} cho khối {line}")
                block = lines[index + 1:end]
                if fence:
                    language = f' class="language-{fence[1]}"' if fence[1] else ""
                    code = escape("\n".join(block))
                    rendered.append(f'<pre tabindex="0"><code{language}>{code}</code></pre>')
                elif line == ":::truoc-sau":
                    visible += sum(bool(IMAGE.fullmatch(item.strip())) for item in block)
                    rendered.append(self.compare(block))
                else:
                    rendered.append(self.more_evidence(block))
                index = end + 1
                continue
            elif evidence and line == ":::tai-xuong":
                flush_paragraph()
                if downloads:
                    rendered.append(downloads)
                    downloads = ""
            elif line == ":::nhung" or line.startswith(":::nhung "):
                flush_paragraph()
                rendered.append(self.embed(line))
            elif line.startswith(("## ", "### ")):
                flush_paragraph()
                marker, heading = line.split(" ", 1)
                level = len(marker)
                rendered.append(f"<h{level}>{self.inline(heading)}</h{level}>")
            elif LIST_ITEM.match(line):
                flush_paragraph()
                kind, index, items = self.render_list(lines, index)
                rendered.append(f"<{kind}>\n{items}\n</{kind}>")
                continue
            elif line.startswith("|") and line.endswith("|"):
                flush_paragraph()
                table, index = self.render_table(lines, index)
                rendered.append(table)
                continue
            elif IMAGE.search(line):
                cursor = 0
                for match in IMAGE.finditer(line):
                    before = line[cursor:match.start()].strip()
                    if before:
                        paragraph.append(before)
                    flush_paragraph()
                    rendered.append(self.figure(match))
                    visible += 1
                    cursor = match.end()
                if line[cursor:].strip():
                    paragraph.append(line[cursor:].strip())
            else:
                paragraph.append(line)
            index += 1
        flush_paragraph()
        if images:
            visible += len(images)
            rendered.append(self.evidence_grid(images))
        if evidence and not 3 <= visible <= 4:
            self.warn("mục Bằng chứng cần 3–4 ảnh hiện sẵn")
        if downloads:
            rendered.append(downloads)
        return "\n".join(rendered)

    def render_list(self, lines, index):
        first = LIST_ITEM.match(lines[index].strip())
        kind = "ul" if first[1] == "-" else "ol"
        items = []
        for line in lines[index:]:
            item = LIST_ITEM.match(line.strip())
            if not item or (item[1] == "-") != (kind == "ul"):
                break
            items.append(f"<li>{self.inline(item[2])}</li>")
        return kind, index + len(items), "\n".join(items)

    def render_table(self, lines, index):
        rows = []
        for line in lines[index:]:
            row = line.strip()
            if not (row.startswith("|") and row.endswith("|")):
                break
            rows.append([cell.strip() for cell in row[1:-1].split("|")])

        headings, body, numeric = [], rows, set()
        if len(rows) > 1 and all(TABLE_SEPARATOR.fullmatch(cell) for cell in rows[1]):
            headings, body = rows[0], rows[2:]
            numeric.update(index for index, cell in enumerate(rows[1])
                           if cell.endswith(":") and not cell.startswith(":"))
        for column in range(max(map(len, body), default=0)):
            values = [row[column] for row in body if len(row) > column and row[column] not in ("", "–", "—", "-")]
            if values and all(NUMERIC_CELL.fullmatch(value) for value in values):
                numeric.add(column)

        def render_row(cells, tag):
            scope = ' scope="col"' if tag == "th" else ""
            rendered = []
            for column, cell in enumerate(cells):
                align = ' class="numeric"' if column in numeric else ""
                rendered.append(f"<{tag}{scope}{align}>{self.inline(cell)}</{tag}>")
            return "<tr>" + "".join(rendered) + "</tr>"

        header = "<thead>" + render_row(headings, "th") + "</thead>" if headings else ""
        return (
            f'<div class="table-wrap" tabindex="0" role="region" aria-label="{self.ui["table_label"]}">'
            "<table>" + header + "<tbody>"
            + "".join(render_row(row, "td") for row in body) + "</tbody></table></div>",
            index + len(rows),
        )

    def check_text(self, text):
        text = IMAGE.sub(r"\1", text)
        text = re.sub(LINK, r"\1", text)
        if INTERNAL_CODE.search(text):
            self.warn("có mã nội bộ trong nội dung")
        if PHONE.search(text):
            self.warn("có chuỗi giống số điện thoại")

    def check_self_praise(self, text):
        plain = re.sub(LINK, r"\1", IMAGE.sub(r"\1", text)).replace("**", "")
        terms = dict.fromkeys(match.group().lower() for match in SELF_PRAISE[self.lang].finditer(plain))
        if terms:
            self.warn(f"có từ tự khen: {', '.join(terms)}")

    def check_v7_text(self, text, *, check_ai=True):
        plain = re.sub(LINK, r"\1", IMAGE.sub(r"\1", text)).replace("**", "")
        terms = dict.fromkeys(match.group().lower() for match in EXPERT_TONE[self.lang].finditer(plain))
        if terms:
            self.warn(f"có từ giọng chuyên gia: {', '.join(terms)}")
        if check_ai:
            for phrase in AI_PRODUCT_PHRASES[self.lang]:
                pattern = re.escape(phrase).replace(r"\ ", "[ -]")
                if phrase.endswith("suggestion"):
                    pattern += "s?"
                plain = re.sub(rf"\b{pattern}\b", "", plain, flags=re.IGNORECASE)
            terms = dict.fromkeys(
                match.group() if match.group() == "AI" else match.group().lower()
                for match in AI_TERMS.finditer(plain)
            )
            if terms:
                self.warn(f"có từ về công cụ AI ngoài mục quy định: {', '.join(terms)}")

    def project_body(self, lines, data):
        required = self.ui["sections"]
        problem, approach, results, evidence, limits = required
        old_sections = OLD_PROJECT_SECTIONS[self.lang]
        chunks = {}
        headings = []
        for title, block in sections(lines):
            replacement = old_sections.get(title, title)
            if title in old_sections:
                self.warn(f"{title}: tiêu đề cũ, đổi thành {replacement}")
            if title in OLD_SUMMARIES:
                continue
            if replacement in required:
                headings.append(replacement)
                chunks.setdefault(replacement, []).extend(block)
            elif title == self.ui["related"]:
                self.warn(f"mục {title} do build tự sinh")
            else:
                if title:
                    self.warn(f"tiêu đề ngoài khuôn: {title}")
                chunks.setdefault(problem, []).extend([f"### {title}", *block] if title else block)
        missing = [heading for heading in required if heading not in headings]
        if missing:
            self.warn(f"thiếu mục: {', '.join(missing)}")
        if tuple(headings) != tuple(title for title in required if title in headings):
            self.warn("các mục bắt buộc chưa đúng thứ tự hoặc bị lặp")

        plain_chunks = []
        for title, block in chunks.items():
            content = "\n".join(block)
            if title == evidence:
                content = CODE_BLOCK.sub("", content)
                content = "\n".join(line for line in content.splitlines()
                                    if not (line.strip().startswith("|") and line.strip().endswith("|")))
            plain_chunks.append(f"{title}\n{content}")
        plain = re.sub(LINK, r"\1", IMAGE.sub(r"\1", "\n".join(plain_chunks)))
        plain = re.sub(r"(?m)^:::nhung\s+([^=\n]+)=.*$", r"\1", plain)
        plain = re.sub(r"(?m)^(?::::truoc-sau|:::xem-them|:::tai-xuong|:::|```[a-zA-Z0-9_-]*)$", "", plain)
        limit = 750 if self.lang == "en" else 650
        if len(re.findall(r"\b\w+(?:[./–-]\w+)*\b", plain)) > limit:
            self.warn(f"phần thân vượt {limit} {'từ' if self.lang == 'en' else 'chữ'}")

        output = []
        for anchor, title in zip(SECTION_IDS, required):
            block = chunks.get(title, [])
            downloads = project_downloads(self, data) if title == evidence else ""
            content = self.markdown(block, evidence=title == evidence, downloads=downloads)
            if title == approach and data.get("ai"):
                content += (f'\n<p class="ai-note"><strong>{self.ui["ai_label"]}</strong> '
                            f'{self.inline(data["ai"])}</p>')
            elif title == results:
                content = project_figures(self, data) + content
            elif title == limits:
                lines_without_code = CODE_BLOCK.sub("", "\n".join(block)).splitlines()
                items = [item[2] for line in lines_without_code if (item := LIST_ITEM.fullmatch(line.strip()))]
                if not 2 <= len(items) <= 6:
                    self.warn(f"mục {limits} cần 2–6 ý")
                lesson = self.ui["lesson_label"]
                if sum(item.startswith(f"**{lesson}**") for item in items) != 1:
                    self.warn(f'mục {limits} cần đúng một ý bắt đầu bằng "**{lesson}**"')
            wide = " article-wide" if title == evidence else ""
            output.append(f'<section class="article-section{wide}" aria-labelledby="{anchor}">'
                          f'<h2 id="{anchor}">{escape(title)}</h2>\n{content}\n</section>')
        return "\n".join(output)

    def evidence_grid(self, images):
        figures = "".join(self.figure(image, plain_caption=True) for image in images)
        return f'<div class="image-grid evidence-grid" data-lightbox-group>{figures}</div>'

    def more_evidence(self, lines):
        images = [IMAGE.fullmatch(line.strip()) for line in lines if line.strip()]
        if not images or not all(images):
            self.warn("khối :::xem-them cần ít nhất một ảnh và mỗi dòng một ảnh")
        valid = [image for image in images if image]
        if not valid:
            return ""
        summary = self.ui["more_evidence"].format(count=len(valid))
        return f'<details class="more-evidence"><summary>{summary}</summary>{self.evidence_grid(valid)}</details>'


def image_dimensions(size):
    return f' width="{size[0]}" height="{size[1]}"' if size else ""


def project_card(page, project, heading="h4"):
    data, lines, _, output = project
    role = data.get("card_role") or data.get("role", "")
    thumb, alt = data.get("thumb", ""), data.get("thumb_alt", "")
    if not thumb:
        evidence_title = page.ui["sections"][3]
        evidence = next((block for title, block in sections(lines) if title == evidence_title), [])
        first_image = IMAGE.search("\n".join(evidence))
        if first_image:
            alt, thumb = first_image.groups()
    thumb_html = ""
    if thumb:
        url, size = page.image_source(thumb)
        dimensions = image_dimensions(size or (16, 10))
        thumb_html = (f'<div class="card-thumb"><img src="{url}" loading="lazy"{dimensions} '
                      f'alt="{escape(alt)}"></div>')
    # The card itself is a link. Keep any Markdown link label as text inside it.
    result = re.sub(LINK, r"\1", data.get("result", ""))
    skills = "".join(f"<li>{escape(skill)}</li>" for skill in split_field(data.get("skills", ""))[:4])
    skill_list = f'<ul class="card-skills">{skills}</ul>' if skills else ""
    return (
        f'<a class="card" href="{page.path(output)}">\n{thumb_html}'
        f'<div class="card-body"><p class="card-role">{escape(role)}</p>'
        f'<{heading}>{escape(data.get("title", ""))}</{heading}>'
        f'<p class="card-result">{page.inline(result)}</p>{skill_list}</div></a>'
    )


def project_groups(page, projects):
    groups = {"bank_group": [], "upbase_group": []}
    for project in projects:
        group = PROJECT_GROUPS.get(project[0].get("group"), "upbase_group")
        groups[group].append(project)
    rendered = []
    for group, entries in groups.items():
        if entries:
            cards = "\n".join(project_card(page, project) for project in entries)
            # 4 thẻ: lưới 2×2 ở khổ rộng để không có thẻ đứng lẻ (MASTER v7)
            grid = "card-grid card-grid-2x2" if len(entries) == 4 else "card-grid"
            rendered.append(f'<section class="project-group"><h3>{page.ui[group]}</h3>'
                            f'<div class="{grid}">{cards}</div></section>')
    return "\n".join(rendered)


def project_downloads(page, data):
    buttons = []
    for item in split_field(data.get("downloads", "")):
        label, equals, path = item.partition("=")
        if not equals or not label.strip() or not path.strip():
            page.warn(f"mục tải xuống sai định dạng: {item}")
            continue
        href, _ = page.link(path.strip())
        html_page = unquote(path.partition("#")[0].partition("?")[0].strip()).lower().endswith(".html")
        action = 'target="_blank" rel="noopener"' if html_page else "download"
        buttons.append(f'<a class="btn btn-secondary" href="{href}" {action}>{escape(label.strip())}</a>')
    return '<div class="actions">' + " ".join(buttons) + "</div>" if buttons else ""


def project_intro(data):
    role = " · ".join(data[key] for key in ("role", "org") if data.get(key))
    tools = " · ".join(split_field(data.get("tools", "")))
    return {
        "title": escape(data.get("title", "")),
        "headline": escape(data.get("headline", "")),
        "role": escape(role or "—"),
        "period": escape(data.get("period") or "—"),
        "scope": escape(data.get("scope") or "—"),
        "tools": escape(tools or "—"),
    }


def labels(page):
    return {key: escape(value) for key, value in page.ui.items() if isinstance(value, str)}


def layout(page, template, site, body, title, description, scripts="", *, project=False, pending=False):
    home = page.path((Path() if pending else page.prefix) / "index.html")
    other_lang = "en" if page.lang == "vi" else "vi"
    alternate = page.path(page.alternate)
    switches = []
    for lang in STRINGS:
        if lang == page.lang:
            switches.append(f'<span aria-current="page" lang="{lang}">{lang.upper()}</span>')
        else:
            switches.append(f'<a href="{alternate}" hreflang="{lang}" lang="{lang}">{lang.upper()}</a>')
    ai_nav = (
        f'<li><a href="{home}#lam-viec-voi-ai">{page.ui["nav_ai"]}</a></li>'
        if site.get("ai_title") else ""
    )
    values = labels(page) | {
        "lang": page.lang,
        "other_lang": other_lang,
        "alternate": alternate,
        "language_switch": '<span aria-hidden="true">|</span>'.join(switches),
        "name": escape(site.get("name", "")),
        "email": escape(site.get("email", "")),
        "contact_text": escape(site.get("contact_text", "")),
        "cv": page.path(CV),
        "stylesheet": page.path(Path("assets/css/site.css")) + "?v=" + sha256(Path(__file__).with_name("assets").joinpath("css", "site.css").read_bytes()).hexdigest()[:8],
        "home": home,
        "page": body,
        "page_title": escape(title),
        "description": escape(description),
        "scripts": scripts,
        "page_class": "project-page" if project else "home-page",
        "projects_current": ' aria-current="true"' if project else "",
        "ai_nav": ai_nav,
        "footer": escape(page.ui["footer"].format(name=site.get("name", ""))),
    }
    return fill(template, **values)


def paired_field(page, data, key):
    pairs = []
    for item in split_field(data.get(key, "")):
        first, equals, second = item.partition("=")
        if not equals or not first.strip() or not second.strip():
            page.warn(f"{key}: mục sai định dạng: {item}")
            continue
        pairs.append((first.strip(), second.strip()))
    return pairs


def figure_strip(page, figures, label=None):
    cells = []
    for number, detail, source in figures:
        comparison = re.search(r"\s(so với|vs\.?)\s", number)
        if number.startswith("~"):
            number_html = f'<span class="figure-compare figure-compare-solo">{escape(number[1:].strip())}</span>'
        elif comparison:
            main = escape(number[:comparison.start()])
            word = escape(comparison[1])
            secondary = escape(number[comparison.end():])
            number_html = (f'{main} <span class="figure-compare">'
                           f'<span class="figure-compare-word">{word}</span> {secondary}</span>')
        else:
            number_html = escape(number)
        cells.append(f'<div class="figure-cell"><p class="figure-number">{number_html}</p>'
                     f'<p class="figure-label">{page.inline(detail)}</p>{source}</div>')
    aria = f' role="group" aria-label="{escape(label)}"' if label else ""
    return f'<div class="figure-strip"{aria}>{"".join(cells)}</div>' if cells else ""


def project_figures(page, data):
    items = split_field(data.get("figures", ""))
    figures = []
    for item in items:
        pair = [part.strip() for part in item.split("=")]
        if len(pair) != 2 or not all(pair) or not re.search(r"\d", pair[0]):
            page.warn(f"figures: cần dạng số=nhãn: {item}")
            continue
        figures.append((*pair, ""))
    if data.get("figures") and not 2 <= len(figures) <= 3:
        page.warn("figures: cần 2–3 mục")
    return figure_strip(page, figures[:3])


def home_highlights(page, site, projects):
    """Dòng điểm nổi bật ở phần mở đầu: `highlights: câu có số=slug | ...` (3 mục)."""
    items = []
    entries = split_field(site.get("highlights", ""))
    if entries and len(entries) != 3:
        page.warn("highlights: cần đúng 3 mục dạng câu=slug")
    for entry in entries:
        text, _, slug = entry.rpartition("=")
        text, slug = text.strip(), slug.strip()
        if not text or not re.search(r"\d", text) or slug not in projects:
            page.warn(f"highlights: cần dạng câu có số=slug đã có: {entry}")
            continue
        data, _, _, output = projects[slug]
        items.append(f'<li>{page.inline(text)} <a href="{page.path(output)}">'
                     f'{escape(data.get("title", ""))}</a></li>')
    if not items:
        return ""
    return f'<ul class="hero-highlights" role="list">{"".join(items)}</ul>'


def home_stats(page, site, projects):
    figures = []
    entries = split_field(site.get("stats", ""))
    if len(entries) != 3:
        page.warn("stats: cần đúng 3 mục dạng số=nhãn=slug")
    for entry in entries:
        parts = [part.strip() for part in entry.split("=")]
        if len(parts) != 3 or not all(parts) or not re.search(r"\d", parts[0]):
            page.warn(f"stats: cần dạng số=nhãn=slug: {entry}")
            if len(parts) == 2 and all(parts) and re.search(r"\d", parts[0]):
                figures.append((*parts, ""))
            continue
        number, label, slug = parts
        source = ""
        if slug not in projects:
            page.warn(f"stats: không tìm thấy slug {slug}")
        else:
            data, _, _, output = projects[slug]
            title = escape(data.get("title", ""))
            source = (f'<p class="figure-source"><a href="{page.path(output)}">'
                      f'{page.ui["source_label"]}: {title}</a></p>')
        figures.append((number, label, source))
    return figure_strip(page, figures[:3], page.ui["stats_label"])


def render_home(page, templates, site, skills, projects, *, pending=False):
    page.check_text("\n".join([*site.values(), *skills]))
    page.check_self_praise("\n".join(site.get(key, "") for key in (
        "lead", "contact_text", "ai_title", "ai_lead", "ai_items", "ai_result",
    )))
    page.check_v7_text("\n".join(site.get(key, "") for key in ("lead", "contact_text", "stats", "highlights")))
    page.check_v7_text("\n".join(site.get(key, "") for key in (
        "ai_title", "ai_lead", "ai_items", "ai_result",
    )), check_ai=False)
    ai_pairs = paired_field(page, site, "ai_items")
    if ("ai_items" in site or site.get("ai_title")) and len(ai_pairs) not in (3, 4):
        page.warn("ai_items: cần 3–4 mục")
    ai_items = "".join(
        f'<li><h3>{page.inline(label)}</h3><p>{page.inline(detail)}</p></li>'
        for label, detail in ai_pairs
    )
    ai_paragraphs = {
        key: f'<p class="{key.replace("_", "-")}">{page.inline(site[key])}</p>' if site.get(key) else ""
        for key in ("ai_lead", "ai_result")
    }
    values = labels(page) | {key: escape(site.get(key, "")) for key in (
        "name", "eyebrow", "lead", "projects_title", "projects_note", "ai_title",
    )}
    values["lead"] = keep_ranges(values["lead"])
    values |= {
        "cv": page.path(CV),
        "stats": home_stats(page, site, projects) if not pending else "",
        "highlights": home_highlights(page, site, projects) if not pending else "",
        "facts": "".join(f"<span>{page.inline(fact)}</span>" for fact in split_field(site.get("facts", ""))),
        "groups": project_groups(page, projects.values()),
        "skills": "\n".join(
            f'<div class="skill"><h3>{page.inline(title)}</h3>{page.markdown(block)}</div>'
            for title, block in sections(skills)
        ),
        "ai_section": fill(templates["ai"], ai_title=values["ai_title"], ai_items=ai_items,
                           **ai_paragraphs) if values["ai_title"] else "",
    }
    body = fill(templates["home"], **values)
    if pending:
        body = (f'<section class="hero"><div class="wrap"><h1>{values["name"]}</h1>'
                f'<p>{page.ui["pending"]}</p></div></section>')
    redirect = ""
    loan = page.prefix / "du-an/vay-tin-chap-so/index.html"
    if loan in (project[3] for project in projects.values()):
        target = page.path(loan)
        file_url, web_url = json.dumps(target), json.dumps(target.removesuffix("index.html"))
        redirect = f"""<script>
    if (location.hash === '#vay-so') {{
      location.replace(location.protocol === 'file:' ? {file_url} : {web_url});
    }}
  </script>"""
    title = page.ui["site_title"].format(name=site.get("name", ""))
    nav_script = page.path(Path("assets/js/nav-current.js"))
    scripts = f'{redirect}\n  <script src="{nav_script}" defer></script>' if not pending else redirect
    return layout(page, templates["base"], site, body, title, site.get("lead", ""), scripts, pending=pending)


def load_projects(content, prefix, warnings, *, slugs=None):
    projects = {}
    for source in sorted((content / "projects").glob("*.md")):
        data, lines = read_content(source)
        if data.get("hidden", "").lower() == "true":
            continue
        slug = data.get("slug", "")
        if not SLUG.fullmatch(slug):
            slug = re.sub(r"[^a-z0-9]+", "-", source.stem.lower()).strip("-") or "du-an"
        if slug in projects:
            warnings.append(f"{display_path(source)}: slug bị trùng: {slug}")
            continue
        if slugs is not None and slug not in slugs:
            continue
        projects[slug] = (data, lines, source, prefix / "du-an" / slug / "index.html")
    return projects


TEXT_SUFFIXES = {".html", ".css", ".js", ".json", ".md", ".sql", ".txt", ".yaml", ".yml", ".csv", ".svg"}


def locked_digest(target):
    """SHA-256 của file khoá. File văn bản đổi CRLF thành LF trước khi băm, để mã khớp bản trong git
    và trên GitHub Pages, bất kể thiết lập core.autocrlf của máy dựng."""
    if target.suffix.lower() in TEXT_SUFFIXES:
        return sha256(target.read_bytes().replace(b"\r\n", b"\n")).hexdigest()
    with target.open("rb") as source:
        return file_digest(source, "sha256").hexdigest()


def order_value(data):
    try:
        return int(data.get("order", ""))
    except ValueError:
        return float("inf")


def render_project(page, project, templates, site, projects):
    data, lines, _, _ = project
    for key in PROJECT_KEYS:
        if not data.get(key):
            page.warn(f"thiếu khoá front matter bắt buộc: {key}")
    if len(split_field(data.get("skills", ""))) > 4:
        page.warn("skills: tối đa 4 mục")
    if data.get("result") and not re.search(r"\d", data["result"]):
        page.warn("result: cần một câu có số")
    if data.get("slug") and not SLUG.fullmatch(data["slug"]):
        page.warn(f"slug không hợp lệ, dùng {page.output.parent.name}")
    if data.get("order") and order_value(data) == float("inf"):
        page.warn("order phải là số nguyên")
    if data.get("group") and data["group"] not in PROJECT_GROUPS:
        page.warn("group phải là ngan-hang, fintech hoặc upbase")
    visible_keys = ("title", "headline", "role", "org", "period", "scope", "result",
                    "card_role", "thumb_alt", "skills", "figures", "tools", "ai")
    download_labels = [item.partition("=")[0] for item in split_field(data.get("downloads", ""))]
    page.check_text("\n".join([data.get(key, "") for key in visible_keys] + download_labels + lines))
    praise_keys = visible_keys if page.lang == "en" else ("headline", "result", "card_role", "thumb_alt", "skills", "figures")
    page.check_self_praise("\n".join([data.get(key, "") for key in praise_keys] + download_labels + lines))
    page.check_v7_text("\n".join([data.get(key, "") for key in visible_keys if key != "ai"] + download_labels + lines))
    page.check_v7_text(data.get("ai", ""), check_ai=False)
    toc_links = "\n".join(f'<li><a href="#{anchor}">{escape(title)}</a></li>'
                          for anchor, title in zip((*SECTION_IDS, RELATED_ID), (*page.ui["sections"], page.ui["related"])))
    group = PROJECT_GROUPS.get(data.get("group"), "upbase_group")
    related = sorted(
        (other for other in projects if other is not project),
        key=lambda other: (PROJECT_GROUPS.get(other[0].get("group"), "upbase_group") != group,
                           order_value(other[0])),
    )[:3]
    body = fill(
        templates["project"], **(labels(page) | project_intro(data)),
        body=page.project_body(lines, data),
        toc_links=toc_links,
        related_id=RELATED_ID,
        cards="\n".join(project_card(page, other, heading="h3") for other in related),
    )
    title = page.ui["project_title"].format(title=data.get("title", ""), name=site.get("name", ""))
    lightbox_labels = json.dumps(page.ui["lightbox"], ensure_ascii=False).replace("<", "\\u003c")
    lightbox = page.path(Path("assets/js/lightbox.js"))
    toc = page.path(Path("assets/js/project-toc.js"))
    scripts = (
        f'<script type="application/json" id="lightbox-labels">{lightbox_labels}</script>\n'
        f'  <script src="{lightbox}" defer></script>\n'
        f'  <script src="{toc}" defer></script>'
    )
    return layout(page, templates["base"], site, body, title, data.get("headline", ""), scripts, project=True)


class HTMLDocument(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.lang = None
        self.ids = set()
        self.links = []
        self.text = {"h1": [], "title": [], "script": []}
        self.capture = None
        self.feed(path.read_text(encoding="utf-8"))
        self.close()

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "html":
            self.lang = attrs.get("lang")
        if attrs.get("id"):
            self.ids.add(attrs["id"])
        self.links.extend(attrs[key] for key in ("href", "src") if attrs.get(key) is not None)
        if tag in self.text:
            self.capture = tag
            self.text[tag].append("")

    def handle_data(self, data):
        if self.capture:
            self.text[self.capture][-1] += data

    def handle_endtag(self, tag):
        if tag == self.capture:
            self.capture = None


def check_locked(documents, project_titles):
    try:
        lock = json.loads((ROOT / "duong-dan-khoa.json").read_text(encoding="utf-8"))
        for entry in lock["pages"]:
            path, lang, slug = entry["path"], entry["lang"], entry["slug"]
            document = documents.get(Path(path))
            if document is None:
                raise FrontMatterError(f"đường dẫn khoá {path}: thiếu trang HTML vừa dựng")
            if document.lang != lang:
                raise FrontMatterError(f"đường dẫn khoá {path}: html lang phải là {lang}")
            if slug is not None:
                content = project_titles.get((lang, slug))
                if content is None or content[0] != Path(path) or not content[1]:
                    raise FrontMatterError(f"đường dẫn khoá {path}: thiếu nội dung của slug {slug}")
                if document.text["h1"] != [content[1]]:
                    raise FrontMatterError(f"đường dẫn khoá {path}: h1 khác title của {slug}")
                if document.text["title"] != [content[2]]:
                    raise FrontMatterError(f"đường dẫn khoá {path}: title HTML khác title của {slug}")
        for path, anchors in lock["anchors"].items():
            document = documents.get(Path(path))
            for anchor in anchors:
                if not document or anchor not in document.ids:
                    raise FrontMatterError(f"đường dẫn khoá {path}: thiếu #{anchor}")
        for path, expected in lock["files"].items():
            target = ROOT / path
            if not target.is_file():
                raise FrontMatterError(f"đường dẫn khoá {path}: thiếu file")
            actual = locked_digest(target)
            if actual != expected:
                raise FrontMatterError(f"đường dẫn khoá {path}: sai SHA-256 (thực tế {actual})")
        redirect = documents[Path("index.html")].text["script"]
        if not any("#vay-so" in script and "location.replace(" in script and "du-an/vay-tin-chap-so/" in script
                   for script in redirect):
            raise FrontMatterError("đường dẫn khoá index.html: thiếu chuyển trang #vay-so")
    except (AttributeError, KeyError, TypeError, json.JSONDecodeError) as error:
        raise FrontMatterError(f"duong-dan-khoa.json sai cấu trúc: {error}") from error
    anchors = sum(map(len, lock["anchors"].values()))
    print(f'Đường dẫn khoá: {len(lock["pages"])} trang, {anchors} anchor, {len(lock["files"])} file – đạt')


def check_links(documents, output_root, warnings):
    external_links = set()
    by_path = {output_root / path: document for path, document in documents.items()}
    for page, document in documents.items():
        for link in dict.fromkeys(document.links):
            try:
                url = urlsplit(link)
            except ValueError:
                warnings.append(f"{page}: liên kết không hợp lệ: {link}")
                continue
            if url.scheme or url.netloc:
                if url.scheme.lower() not in {"data"}:
                    external_links.add(link)
                path = url.path.lower().rstrip("/")
                if url.hostname == "github.com" and (path == PRIVATE_REPO or path.startswith(PRIVATE_REPO + "/")):
                    warnings.append(f"{page}: liên kết GitHub của nội dung cũ cần thay: {link}")
                continue
            path = unquote(url.path)
            if not path:
                target = output_root / page
            elif path.startswith("/"):
                target = (output_root / path.lstrip("/")).resolve()
            else:
                target = (output_root / page.parent / path).resolve()
            if target.is_relative_to(ROOT) or target.is_relative_to(output_root):
                if target.is_dir():
                    target /= "index.html"
                if target.is_file():
                    fragment = unquote(url.fragment)
                    if not fragment:
                        continue
                    if target.suffix.lower() in {".htm", ".html", ".svg"}:
                        if target not in by_path:
                            by_path[target] = HTMLDocument(target)
                        if fragment in by_path[target].ids:
                            continue
                    warnings.append(f"{page}: liên kết nội bộ thiếu anchor #{fragment}: {link}")
                    continue
            warnings.append(f"{page}: liên kết nội bộ thiếu file đích: {link}")
    print(f"Liên kết ngoài ({len(external_links)}):")
    for link in sorted(external_links):
        print(f"- {link}")


def build(content, output_root):
    preview = content != CONTENT
    warnings = []
    catalogs, sources = {}, {}
    for lang, prefix in (("vi", Path()), ("en", Path("en"))):
        selected = load_projects(content / prefix, prefix, warnings, slugs=sources.get("vi") if not preview else None)
        # A sparse preview renders only its own pages and links to the existing site for the rest.
        catalog = load_projects(CONTENT / prefix, prefix, warnings) | selected if preview else selected
        catalogs[lang] = dict(sorted(catalog.items(), key=lambda item: order_value(item[1][0])))
        sources[lang] = selected

    for slug in catalogs["vi"]:
        if slug not in catalogs["en"]:
            warnings.append(f"thiếu bản tiếng Anh: {slug}")
    templates = {
        name: (ROOT / f"templates/{name}.html").read_text(encoding="utf-8")
        for name in ("base", "home", "project", "ai")
    }
    homes = {"vi": Path("index.html"), "en": Path("en/index.html")}
    outputs = set(homes.values()) | {project[3] for entries in sources.values() for project in entries.values()}
    pages = {}
    project_titles = {}
    vi_site = {}
    for lang, home_output in homes.items():
        opposite = "en" if lang == "vi" else "vi"
        source = content / home_output.parent / "site.md"
        pending = lang == "en" and not source.is_file()
        if pending:
            warnings.append(f"{display_path(source)}: thiếu bản tiếng Anh: trang chủ")
            site = {key: vi_site.get(key, "") for key in ("name", "email")}
            site["lead"] = STRINGS["en"]["pending"]
            skills = []
        else:
            site, skills = read_content(source)
        if lang == "vi":
            vi_site = site
        home = Page(source, home_output, outputs, output_root, warnings, lang)
        home.alternate = homes[opposite]
        pages[home_output] = render_home(home, templates, site, skills, catalogs[lang], pending=pending)
        for slug, project in sources[lang].items():
            data, _, project_source, output = project
            page = Page(project_source, output, outputs, output_root, warnings, lang)
            other = catalogs[opposite].get(slug)
            page.alternate = other[3] if other else homes[opposite]
            pages[output] = render_project(page, project, templates, site, catalogs[lang].values())
            title = data.get("title", "")
            html_title = page.ui["project_title"].format(title=title, name=site.get("name", ""))
            project_titles[lang, slug] = (output, title, html_title)

    for output, html in pages.items():
        target = output_root / output
        target.parent.mkdir(parents=True, exist_ok=True)
        clean_html = "\n".join(line.rstrip() for line in html.splitlines()) + "\n"
        target.write_text(clean_html, encoding="utf-8")
    documents = {output: HTMLDocument(output_root / output) for output in pages}
    if not preview:
        check_locked(documents, project_titles)
    check_links(documents, output_root, warnings)
    for warning in warnings:
        print(f"CẢNH BÁO: {warning}")
    print(f"{len(pages)} trang, {len(warnings)} cảnh báo")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Dựng các trang HTML của portfolio.")
    parser.add_argument("--content", type=Path, default=CONTENT, help="thư mục nội dung dựng thử")
    parser.add_argument("--out", type=Path, default=ROOT, help="thư mục nhận các trang HTML")
    args = parser.parse_args()
    content, output_root = args.content.resolve(), args.out.resolve()
    try:
        if content != CONTENT and output_root == ROOT:
            raise FrontMatterError("--content dùng để dựng thử, cần --out riêng")
        build(content, output_root)
    except (FrontMatterError, OSError) as error:
        print(f"LỖI: {error}", file=sys.stderr)
        sys.exit(1)
