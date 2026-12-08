from html import escape
import json
from pathlib import Path
import re
import struct
import sys
from urllib.parse import quote, unquote, urlsplit, urlunsplit
from xml.etree import ElementTree


ROOT = Path(__file__).resolve().parent
PROJECT_KEYS = (
    "title", "headline", "slug", "order", "role", "period", "scope", "ai", "result", "cover", "cover_alt",
)
SECTION_IDS = ("tom-tat", "boi-canh", "cach-tiep-can", "bang-chung", "ket-qua", "bai-hoc")
STRINGS = {
    "vi": {
        "sections": ("Tóm tắt", "Bối cảnh", "Cách tiếp cận", "Bằng chứng", "Kết quả",
                     "Bài học và hướng học tiếp"),
        "summary": ("Bối cảnh", "Vai trò", "Kết quả"),
        "skip": "Bỏ qua tới nội dung", "nav": "Điều hướng chính", "language": "Ngôn ngữ",
        "projects": "Dự án", "skills_label": "Kỹ năng", "contact": "Liên hệ",
        "nav_ai": "Làm việc với AI", "cv_label": "Tải CV (PDF)", "email_label": "Gửi email",
        "home_label": "Trang chủ", "related": "Dự án khác", "more": "Xem dự án",
        "bank_group": "Ngân hàng và fintech", "upbase_group": "Công việc tại UpBase · 09–12/2026",
        "role_label": "Vai trò", "period_label": "Thời gian", "scope_label": "Phạm vi",
        "tools_label": "Công cụ", "toc": "Mục lục", "ai_label": "Vai trò của AI.",
        "stats_label": "Số liệu nổi bật", "fullscreen": "Mở toàn màn hình",
        "more_evidence": "Xem thêm bằng chứng ({count} hình)", "before": "Trước", "after": "Sau",
        "footer": "© 2026 {name}", "site_title": "{name} – Business Analyst",
        "project_title": "{title} – {name}",
        "lightbox": {"title": "Ảnh phóng to", "close": "Đóng", "zoom": "Kích thước gốc",
                     "previous": "Ảnh trước", "next": "Ảnh sau"},
    },
    "en": {
        "sections": ("Summary", "Context", "Approach", "Evidence", "Results", "Lessons and next steps"),
        "summary": ("Context", "Role", "Result"),
        "skip": "Skip to content", "nav": "Main navigation", "language": "Language",
        "projects": "Projects", "skills_label": "Skills", "contact": "Contact",
        "nav_ai": "Working with AI", "cv_label": "CV (PDF)", "email_label": "Send email",
        "home_label": "Home", "related": "Other projects", "more": "View project",
        "bank_group": "Banking and fintech", "upbase_group": "Work at UpBase · Sep–Dec 2026",
        "role_label": "Role", "period_label": "Period", "scope_label": "Scope",
        "tools_label": "Tools", "toc": "Contents", "ai_label": "Role of AI.",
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
    "Tóm tắt 30 giây": "Tóm tắt",
    "Bài toán": "Bối cảnh",
    "Cách tôi làm": "Cách tiếp cận",
    "Kết quả và sản phẩm": "Kết quả",
    "Điều tôi học được": "Bài học và hướng học tiếp",
}
SUMMARY_ITEM = re.compile(r"\*\*(.+?)([.:])\*\*\s+(.+)")
PROJECT_GROUPS = {"ngan-hang": "bank_group", "fintech": "bank_group", "upbase": "upbase_group"}
SELF_PRAISE = {
    "vi": re.compile(
        r"\b(?:trọn vẹn|đầy đủ|xuất sắc|toàn diện|chuyên sâu|thành thạo|vượt trội|hiệu quả cao|đột phá)\b",
        re.IGNORECASE,
    ),
    "en": re.compile(
        r"\b(?:excellent|outstanding|comprehensive|expert|proficient|world[- ]class|cutting[- ]edge|"
        r"seamless|robust|passionate|highly skilled|exceptional|best[- ]in[- ]class)\b", re.IGNORECASE,
    ),
}
INTERNAL_CODE = re.compile(r"\b(MS|TĐ|FR|BR|US|TC|NFR|KPI)-?\d+\b")
PHONE = re.compile(r"(?<![\w+])(?:\+84|0)(?:[ .\u00a0-]*\d){9,10}(?![ .\u00a0-]*\d)")
LINK = r"\[([^\]\n]+)\]\(([^\s)]+(?:\([^()\n]*\)[^\s)]*)*)\)"
IMAGE = re.compile("!" + LINK)
INLINE = re.compile(r"\*\*(.+?)\*\*|(?<!!)" + LINK)
LIST_ITEM = re.compile(r"^(-|\d+\.)\s+(.+)$")
TABLE_SEPARATOR = re.compile(r":?-{3,}:?")
CODE_FENCE = re.compile(r"```([a-zA-Z0-9_-]*)")
CODE_BLOCK = re.compile(r"(?ms)^[^\S\n]*```[a-zA-Z0-9_-]*[^\S\n]*\n.*?(?:^[^\S\n]*```[^\S\n]*$|\Z)")
SLOT = re.compile(r"\{\{ (\w+) \}\}")
SLUG = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*")


class FrontMatterError(ValueError):
    pass


def read_content(path):
    lines = path.read_text(encoding="utf-8-sig").splitlines()
    if not lines or lines[0] != "---" or "---" not in lines[1:]:
        raise FrontMatterError(f"{path.relative_to(ROOT)}: thiếu dòng phân cách ---")
    end = lines.index("---", 1)
    data = {}
    for number, line in enumerate(lines[1:end], start=2):
        key, colon, value = line.partition(":")
        if not colon or not re.fullmatch(r"[a-z][a-z_0-9]*", key) or key in data:
            raise FrontMatterError(f"{path.relative_to(ROOT)}:{number}: sai cú pháp front matter")
        data[key] = value.strip()
    return data, lines[end + 1:]


def fill(template, **values):
    return SLOT.sub(lambda match: values[match[1]], template)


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
    def __init__(self, source, output, outputs, warnings, lang):
        self.source = source.relative_to(ROOT)
        self.output = output
        self.root = "../" * (len(output.parts) - 1)
        self.outputs = outputs
        self.warnings = warnings
        self.lang = lang
        self.ui = STRINGS[lang]
        self.prefix = Path("en") if lang == "en" else Path()
        self.alternate = self.prefix / "index.html"
        self.toc_entries = []

    def path(self, output):
        return self.root + output.as_posix()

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
        local_url = self.root + quote(relative.as_posix(), safe="/")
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
            label_class = "comparison-label is-after" if label == self.ui["after"] else "comparison-label"
            badge = f'<span class="{label_class}">{label}</span> '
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
        stacked = " comparison-stacked" if any(w / h >= 2.2 for w, h in sizes) else ""
        figures = []
        for image, source, label in zip(images, sources, (self.ui["before"], self.ui["after"])):
            if not image[1].startswith(label + ":"):
                self.warn(f'chú thích ảnh trong cặp phải bắt đầu bằng "{label}:"')
            figures.append(self.figure(image, label, source=source, aspect_ratio=aspect_ratio))
        return f'<div class="image-grid comparison-grid{stacked}" data-lightbox-group>{"".join(figures)}</div>'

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

    def markdown(self, lines):
        rendered = []
        paragraph = []
        index = 0

        def flush_paragraph():
            if paragraph:
                rendered.append(f'<p>{self.inline(" ".join(paragraph))}</p>')
                paragraph.clear()

        while index < len(lines):
            line = lines[index].strip()
            fence = CODE_FENCE.fullmatch(line)
            if not line:
                flush_paragraph()
            elif fence or line == ":::truoc-sau":
                flush_paragraph()
                closing = "```" if fence else ":::"
                end = index + 1
                while end < len(lines) and lines[end].strip() != closing:
                    end += 1
                if end == len(lines):
                    self.warn(f"thiếu dòng đóng {closing}")
                block = lines[index + 1:end]
                if fence:
                    language = f' class="language-{fence[1]}"' if fence[1] else ""
                    code = escape("\n".join(block))
                    rendered.append(f'<pre tabindex="0"><code{language}>{code}</code></pre>')
                elif end < len(lines):
                    rendered.append(self.compare(block))
                else:
                    rendered.append(self.markdown(block))
                index = end + 1
                continue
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
                    cursor = match.end()
                if line[cursor:].strip():
                    paragraph.append(line[cursor:].strip())
            else:
                paragraph.append(line)
            index += 1
        flush_paragraph()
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

        def render_row(cells, tag):
            attrs = ' scope="col"' if tag == "th" else ""
            return "<tr>" + "".join(
                f"<{tag}{attrs}>{self.inline(cell)}</{tag}>" for cell in cells
            ) + "</tr>"

        header = ""
        body = rows
        if len(rows) > 1 and all(TABLE_SEPARATOR.fullmatch(cell) for cell in rows[1]):
            header = "<thead>" + render_row(rows[0], "th") + "</thead>"
            body = rows[2:]
        return (
            '<div class="table-wrap" tabindex="0"><table>' + header + "<tbody>"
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

    def summary(self, lines, *, check_labels):
        expected = self.ui["summary"]
        summary_name = self.ui["sections"][0]
        items = [LIST_ITEM.fullmatch(line.strip()) for line in lines if line.strip()]
        if len(items) != 3 or not all(item and item[1] == "-" for item in items):
            if check_labels:
                self.warn(f"mục {summary_name} cần đúng 3 dòng danh sách với nhãn {', '.join(expected)}")
            return self.markdown(lines)

        values = [item[2] for item in items]
        if check_labels:
            values = [re.sub(r"^(\*\*[^*]+)\*\*:", r"\1:**", value) for value in values]
            labels = [SUMMARY_ITEM.fullmatch(value) for value in values]
            if tuple(label[1] if label else "" for label in labels) != expected:
                self.warn(f"nhãn tóm tắt phải theo thứ tự {', '.join(expected)}, in đậm và có dấu câu")
            if any(label and label[2] == ":" for label in labels):
                self.warn("nhãn tóm tắt nên kết thúc bằng dấu chấm")

        boxes = "\n".join(f'<p class="summary-item">{self.inline(value)}</p>' for value in values)
        return f'<div class="grid grid-three summary-grid">{boxes}</div>'

    def project_body(self, lines):
        chunks = list(sections(lines))
        required = self.ui["sections"]
        summary_name, _, _, evidence_name, _, lessons_name = required
        section_ids = dict(zip(required, SECTION_IDS))
        headings = tuple(title for title, _ in chunks if title)
        for title in headings:
            if self.lang == "vi" and title in OLD_PROJECT_SECTIONS:
                self.warn(f"{title}: tiêu đề cũ, đổi thành {OLD_PROJECT_SECTIONS[title]}")
        missing = [heading for heading in required if heading not in headings]
        if missing:
            self.warn(f"thiếu mục: {', '.join(missing)}")
        if tuple(title for title in headings if title in required) != tuple(
            title for title in required if title in headings
        ):
            self.warn("các mục bắt buộc chưa đúng thứ tự hoặc bị lặp")
        body = "\n".join(lines)
        plain = re.sub(LINK, r"\1", IMAGE.sub(r"\1", body))
        plain = re.sub(r"(?m)^:::nhung\s+([^=\n]+)=.*$", r"\1", plain)
        plain = re.sub(r"(?m)^(?::::truoc-sau|:::xem-them|:::|```[a-zA-Z0-9_-]*)$", "", plain)
        limit = 750 if self.lang == "en" else 650
        if len(re.findall(r"\b\w+(?:[./–-]\w+)*\b", plain)) > limit:
            self.warn(f"phần thân vượt {limit} {'từ' if self.lang == 'en' else 'chữ'}")
        visible = re.sub(r"(?ms)^:::xem-them$.*?^:::$", "", CODE_BLOCK.sub("", body))
        if len(IMAGE.findall(visible)) > 5:
            self.warn("phần thân có hơn 5 ảnh hiện sẵn; đưa phần còn lại vào khối :::xem-them")

        output = []
        for index, (title, block) in enumerate(chunks, start=1):
            if not title:
                output.append(self.markdown(block))
                continue
            anchor = section_ids.get(title, f"muc-{index}")
            if any(entry[0] == anchor for entry in self.toc_entries):
                anchor = f"muc-{index}"
            self.toc_entries.append((anchor, title))
            if title == summary_name or (self.lang == "vi" and title == "Tóm tắt 30 giây"):
                content = self.summary(block, check_labels=title == summary_name)
            elif title == evidence_name:
                content = self.evidence(block)
            else:
                if title == lessons_name:
                    lessons = CODE_BLOCK.sub("", "\n".join(block)).splitlines()
                    count = sum(line.strip().startswith("- ") for line in lessons)
                    if count < 2:
                        self.warn(f"mục {lessons_name} cần ít nhất 2 ý")
                    elif count > 6:
                        self.warn(f"mục {lessons_name} có hơn 6 ý")
                content = self.markdown(block)
            wide = " article-wide" if title in (summary_name, evidence_name) else ""
            output.append(f'<section class="article-section{wide}" aria-labelledby="{anchor}">'
                          f'<h2 id="{anchor}">{self.inline(title)}</h2>\n{content}\n</section>')
        return "\n".join(output)

    def toc(self):
        return "<ul>" + "".join(
            f'<li><a href="#{anchor}">{escape(title)}</a></li>'
            for anchor, title in self.toc_entries
        ) + "</ul>"

    def evidence_grid(self, images):
        figures = "".join(self.figure(image, plain_caption=True) for image in images)
        return f'<div class="image-grid evidence-grid" data-lightbox-group>{figures}</div>'

    def evidence(self, lines):
        lines = [line.strip() for line in lines if line.strip()]
        rendered, singles = [], []
        visible = 0
        index = 0
        while index < len(lines):
            line = lines[index]
            index += 1
            image = IMAGE.fullmatch(line)
            if image:
                visible += 1
                singles.append(image)
                continue
            if line not in (":::truoc-sau", ":::xem-them"):
                self.warn("mục Bằng chứng chỉ chấp nhận mỗi dòng một ảnh hoặc khối ảnh")
                continue
            if singles:
                rendered.append(self.evidence_grid(singles))
                singles.clear()
            start = index
            while index < len(lines) and lines[index] not in (":::", ":::truoc-sau", ":::xem-them"):
                index += 1
            block = lines[start:index]
            if index < len(lines) and lines[index] == ":::":
                index += 1
            else:
                self.warn(f"thiếu dòng đóng ::: cho khối {line[3:]}")
            if line == ":::truoc-sau":
                visible += sum(bool(IMAGE.fullmatch(item)) for item in block)
                rendered.append(self.compare(block))
            else:
                more = [IMAGE.fullmatch(item) for item in block]
                if not all(more):
                    self.warn("mục Bằng chứng chỉ chấp nhận mỗi dòng một ảnh")
                more = [item for item in more if item]
                if more:
                    summary = self.ui["more_evidence"].format(count=len(more))
                    rendered.append(f'<details class="more-evidence"><summary>{summary}</summary>'
                                    f'{self.evidence_grid(more)}</details>')
        if singles:
            rendered.append(self.evidence_grid(singles))
        if not 3 <= visible <= 4:
            self.warn("mục Bằng chứng cần 3–4 ảnh hiện sẵn")
        return "\n".join(rendered)

def image_dimensions(size):
    return f' width="{size[0]}" height="{size[1]}"' if size else ""


def tag_html(data):
    tag = escape(data.get("tag", ""))
    style = " bank" if data.get("tag_style") == "bank" else ""
    return f'<span class="tag{style}">{tag}</span>' if tag else ""


def project_meta(data):
    parts = [escape(data[key]) for key in ("role", "org", "period") if data.get(key)]
    return " · ".join(f'<span class="nowrap">{part}</span>' for part in parts)


def project_card(page, project, compact=False, show_cover=True):
    data, _, _, output = project
    heading = escape(data.get("title", ""))
    headline = escape(data.get("headline", ""))
    subtitle = f'<p class="card-headline">{headline}</p>' if headline else ""
    cover = ""
    if data.get("cover") and show_cover:
        url, target = page.link(data["cover"])
        diagram = ' class="diagram"' if data["cover"].lower().endswith(".svg") else ""
        alt = escape(data.get("cover_alt", ""))
        dimensions = image_dimensions(page.image_size(target, data["cover"]))
        cover = f'<div class="cover"><img{diagram} src="{url}" alt="{alt}"{dimensions}></div>'
    result = f'<p class="result">{page.inline(data["result"])}</p>' if show_cover and data.get("result") else ""
    card_class = "card card-compact" if compact else "card card-featured"
    heading_tag = "h4" if show_cover else "h3"
    return (
        f'<a class="{card_class}" href="{page.root}{output.as_posix()}">\n{cover}'
        f'<div class="card-body">{tag_html(data)}<{heading_tag}>{heading}</{heading_tag}>{subtitle}{result}'
        f'<div class="card-meta"><span>{project_meta(data)}</span>'
        f'<span class="more">{page.ui["more"]}'
        '<svg class="icon" aria-hidden="true" viewBox="0 0 24 24">'
        '<path d="m12 5 7 7-7 7m7-7H5"/></svg></span></div></div></a>'
    )


def project_groups(page, projects):
    groups = {"bank_group": [], "upbase_group": []}
    for project in projects:
        group = project[0].get("group")
        groups[PROJECT_GROUPS.get(group, "upbase_group")].append(project)

    rendered = []
    for group, entries in groups.items():
        if not entries:
            continue
        compact = group == "upbase_group"
        cards = "\n".join(project_card(page, project, compact) for project in entries)
        grid_class = "grid grid-three" if compact else "grid featured-grid"
        rendered.append(
            f'<section class="project-group"><h3>{page.ui[group]}</h3>'
            f'<div class="{grid_class}">{cards}</div></section>'
        )
    return "\n".join(rendered)


def project_intro(page, data):
    role = " · ".join(data[key] for key in ("role", "org") if data.get(key))
    ai = escape(data.get("ai", ""))
    buttons = []
    for item in split_field(data.get("downloads", "")):
        label, equals, path = item.partition("=")
        if not equals or not label.strip() or not path.strip():
            page.warn(f"mục tải xuống sai định dạng: {item}")
            continue
        path = path.strip()
        href, _ = page.link(path)
        html_page = unquote(path.partition("#")[0].partition("?")[0]).lower().endswith(".html")
        action = 'target="_blank" rel="noopener"' if html_page else "download"
        buttons.append(f'<a class="btn btn-primary" href="{href}" {action}>{escape(label.strip())}</a>')
    tools = "".join(f'<li>{escape(tool)}</li>' for tool in split_field(data.get("tools", "")))
    return {
        "tag": tag_html(data),
        "title": escape(data.get("title", "")),
        "headline": escape(data.get("headline", "")),
        "role": escape(role or "—"),
        "period": escape(data.get("period") or "—"),
        "scope": escape(data.get("scope") or "—"),
        "tools": f'<ul class="tool-list">{tools}</ul>' if tools else "—",
        "ai_note": f'<aside class="ai-note"><strong>{page.ui["ai_label"]}</strong> {ai}</aside>' if ai else "",
        "downloads": '<div class="actions">' + " ".join(buttons) + "</div>" if buttons else "",
    }


def labels(page):
    return {key: escape(value) for key, value in page.ui.items() if isinstance(value, str)}


def layout(page, template, site, body, title, description, scripts="", *, pending=False):
    cv, _ = page.link(site.get("cv", ""))
    home_output = (Path() if pending else page.prefix) / "index.html"
    home = page.path(home_output)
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
        "cv": cv,
        "root": page.root,
        "home": home,
        "page": body,
        "page_title": escape(title),
        "description": escape(description),
        "scripts": scripts,
        "ai_nav": ai_nav,
        "footer": escape(page.ui["footer"].format(name=site.get("name", ""))),
    }
    return fill(template, **values)


def paired_field(page, data, key, count):
    pairs = []
    for item in split_field(data.get(key, "")):
        first, equals, second = item.partition("=")
        if not equals or not first.strip() or not second.strip():
            page.warn(f"{key}: mục sai định dạng: {item}")
            continue
        pairs.append((first.strip(), second.strip()))
    if key in data and len(pairs) != count:
        page.warn(f"{key}: cần đúng {count} mục")
    return pairs


def render_home(page, templates, site, skills, projects, *, pending=False):
    page.check_text("\n".join([*site.values(), *skills]))
    page.check_self_praise("\n".join(site.get(key, "") for key in (
        "lead", "contact_text", "ai_title", "ai_lead", "ai_items", "ai_result",
    )))
    cv, _ = page.link(site.get("cv", ""))
    stats = "".join(f'<div><dt>{page.inline(label)}</dt><dd>{escape(number)}</dd></div>'
                    for number, label in paired_field(page, site, "stats", 3))
    stats = f'<dl class="stats" aria-label="{page.ui["stats_label"]}">{stats}</dl>' if stats else ""
    ai_items = "".join(
        f'<li><h3>{page.inline(label)}</h3><p>{page.inline(detail)}</p></li>'
        for label, detail in paired_field(page, site, "ai_items", 4)
    )
    values = labels(page) | {key: escape(site.get(key, "")) for key in (
        "name", "eyebrow", "role", "lead", "projects_title", "projects_note", "email", "ai_title",
    )}
    values |= {
        "cv": cv,
        "stats": stats,
        "facts": "".join(f"<span>{page.inline(fact)}</span>" for fact in split_field(site.get("facts", ""))),
        "groups": project_groups(page, projects),
        "skills": "\n".join(
            f'<div class="skill"><h3>{page.inline(title)}</h3>{page.markdown(block)}</div>'
            for title, block in sections(skills)
        ),
        "ai_section": fill(templates["ai"], ai_title=values["ai_title"], ai_items=ai_items,
                           ai_lead=page.inline(site.get("ai_lead", "")),
                           ai_result=page.inline(site.get("ai_result", ""))) if values["ai_title"] else "",
    }
    body = fill(templates["home"], **values)
    if pending:
        body = f'<section class="hero"><div class="wrap"><h1>{values["name"]}</h1><p>{page.ui["pending"]}</p></div></section>'
    redirect = ""
    loan = page.prefix / "du-an/vay-tin-chap-so/index.html"
    if loan in page.outputs:
        redirect = """<script>
    if (location.hash === '#vay-so') {
      location.replace(location.protocol === 'file:'
        ? 'du-an/vay-tin-chap-so/index.html'
        : 'du-an/vay-tin-chap-so/');
    }
  </script>"""
    title = page.ui["site_title"].format(name=site.get("name", ""))
    return layout(page, templates["base"], site, body, title, site.get("lead", ""), redirect, pending=pending)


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
            warnings.append(f"{source.relative_to(ROOT)}: slug bị trùng: {slug}")
            continue
        if slugs is not None and slug not in slugs:
            continue
        projects[slug] = (data, lines, source, prefix / "du-an" / slug / "index.html")
    return dict(sorted(projects.items(), key=lambda item: order_value(item[1][0])))


def render_project(page, project, templates, site, projects):
    data, lines, _, _ = project
    for key in PROJECT_KEYS:
        if not data.get(key):
            page.warn(f"thiếu khoá front matter bắt buộc: {key}")
    if data.get("slug") and not SLUG.fullmatch(data["slug"]):
        page.warn(f"slug không hợp lệ, dùng {page.output.parent.name}")
    if data.get("order") and order_value(data) == float("inf"):
        page.warn("order phải là số nguyên")
    if data.get("group") and data["group"] not in PROJECT_GROUPS:
        page.warn("group phải là ngan-hang, fintech hoặc upbase")
    visible_keys = ("title", "headline", "tag", "role", "org", "period", "scope", "result",
                    "cover_alt", "tools", "ai")
    download_labels = [item.partition("=")[0] for item in split_field(data.get("downloads", ""))]
    page.check_text("\n".join([data.get(key, "") for key in visible_keys] + download_labels + lines))
    praise_keys = visible_keys if page.lang == "en" else ("headline", "result")
    page.check_self_praise("\n".join([data.get(key, "") for key in praise_keys] + download_labels + lines))
    check_body = page.project_body(lines)
    body = fill(
        templates["project"],
        **(labels(page) | project_intro(page, data)),
        home=page.path(page.prefix / "index.html"),
        body=check_body,
        toc_links=page.toc(),
        cards="\n".join(project_card(page, other, compact=True, show_cover=False)
                        for other in projects if other is not project),
    )
    title = page.ui["project_title"].format(title=data.get("title", ""), name=site.get("name", ""))
    lightbox_labels = json.dumps(page.ui["lightbox"], ensure_ascii=False).replace("<", "\\u003c")
    scripts = (
        f'<script type="application/json" id="lightbox-labels">{lightbox_labels}</script>\n'
        f'  <script src="{page.root}assets/js/lightbox.js" defer></script>\n'
        f'  <script src="{page.root}assets/js/project-toc.js" defer></script>'
    )
    return layout(page, templates["base"], site, body, title, data.get("headline", ""), scripts)


def build():
    content = ROOT / "content"
    vi_source, en_source = content / "site.md", content / "en/site.md"
    vi_site, vi_skills = read_content(vi_source)
    warnings = []
    pending = not en_source.is_file()
    if pending:
        warnings.append("content/en/site.md: thiếu bản tiếng Anh: trang chủ")
        en_site = {key: vi_site.get(key, "") for key in ("name", "email")}
        en_site["lead"] = STRINGS["en"]["pending"]
        en_skills = []
    else:
        en_site, en_skills = read_content(en_source)
    en_site["cv"] = en_site.get("cv") or vi_site.get("cv", "")

    vi_projects = load_projects(content, Path(), warnings)
    en_projects = load_projects(content / "en", Path("en"), warnings, slugs=vi_projects)
    for slug in vi_projects:
        if slug not in en_projects:
            warnings.append(f"thiếu bản tiếng Anh: {slug}")
    templates = {
        name: (ROOT / f"templates/{name}.html").read_text(encoding="utf-8")
        for name in ("base", "home", "project", "ai")
    }
    vi_home, en_home = Path("index.html"), Path("en/index.html")
    outputs = {vi_home, en_home, *(project[3] for project in vi_projects.values()),
               *(project[3] for project in en_projects.values())}
    pages = {}
    for lang, source, data, skills, projects, other in (
        ("vi", vi_source, vi_site, vi_skills, vi_projects, en_projects),
        ("en", en_source, en_site, en_skills, en_projects, vi_projects),
    ):
        home_output, alt_home = (vi_home, en_home) if lang == "vi" else (en_home, vi_home)
        home = Page(source, home_output, outputs, warnings, lang)
        home.alternate = alt_home
        pages[home_output] = render_home(home, templates, data, skills, projects.values(),
                                         pending=pending and lang == "en")
        for slug, project in projects.items():
            _, _, project_source, output = project
            page = Page(project_source, output, outputs, warnings, lang)
            page.alternate = other[slug][3] if slug in other else alt_home
            pages[output] = render_project(page, project, templates, data, projects.values())

    for output, html in pages.items():
        target = ROOT / output
        target.parent.mkdir(parents=True, exist_ok=True)
        clean_html = "\n".join(line.rstrip() for line in html.splitlines()) + "\n"
        target.write_text(clean_html, encoding="utf-8")
    for warning in warnings:
        print(f"CẢNH BÁO: {warning}")
    print(f"{len(pages)} trang, {len(warnings)} cảnh báo")


def order_value(data):
    try:
        return int(data.get("order", ""))
    except ValueError:
        return float("inf")


if __name__ == "__main__":
    try:
        build()
    except FrontMatterError as error:
        print(f"LỖI: {error}", file=sys.stderr)
        sys.exit(1)
