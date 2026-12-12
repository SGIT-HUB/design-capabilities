"""校验设计能力知识库目录或 ZIP 归档，无需解压。"""

import argparse
import json
import os
import re
import stat
import sys
from pathlib import Path, PurePosixPath
from urllib.parse import unquote, urlsplit
from zipfile import BadZipFile, ZipFile


REQUIRED = {
    "README.md", "AGENTS.md", "PROJECT_SPEC.md", "capabilities.json",
    "CONTRIBUTING.md", "CHANGELOG.md", "cases/TEMPLATE.md", "tools/validate.py",
}
ID = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*(?:\.[a-z0-9]+(?:-[a-z0-9]+)*)+")
# 本机开发目录不参与工作区校验。ZIP 是交付物，仍逐项检查。
SKIP_DIRS = {".git", ".venv", "__pycache__", ".pytest_cache", ".idea", ".vscode"}
HEADING = re.compile(r"^#{1,6} +(.+)$", re.MULTILINE)
LINK = re.compile(r"\]\(([^()\s]+)\)")


def safe_path(name):
    """只接受仓库内规范的相对路径，目录与 ZIP 使用同一规则。"""
    path = PurePosixPath(name)
    if (not path.parts or path.as_posix() != name or path.is_absolute()
            or ".." in path.parts or "\\" in name or ":" in name
            or ".git" in path.parts):
        raise ValueError(f"无效的仓库路径，{name}")
    return path


def raise_walk_error(error):
    # os.walk 默认略过不可读目录，可能把不完整的检查误报为通过。
    raise error


def read_files(target):
    if target.is_dir():
        files = {}
        # 进入子目录之前就排除 Git 元数据和缓存，避免遍历对象库与虚拟环境。
        for root, dirs, names in os.walk(target, onerror=raise_walk_error):
            parent = Path(root)
            dirs[:] = [d for d in dirs if d not in SKIP_DIRS
                       and not (parent == target and d in {"local", "backups"})]
            for child in dirs + names:
                path = parent / child
                name = path.relative_to(target).as_posix()
                safe_path(name)
                if path.is_symlink() or (
                    getattr(path.lstat(), "st_file_attributes", 0) & stat.FILE_ATTRIBUTE_REPARSE_POINT
                ):
                    raise ValueError(f"仓库含符号链接或重解析点，无法校验 {name}")
                if path.is_file():
                    files[name] = path.read_bytes()
        return files
    with ZipFile(target) as archive:
        files = {}
        names = set()
        for entry in archive.infolist():
            name = entry.filename.removesuffix("/")
            safe_path(name)
            if name.casefold() in names or stat.S_ISLNK(entry.external_attr >> 16):
                raise ValueError(f"归档路径重复或包含符号链接，{name}")
            names.add(name.casefold())
            if not entry.is_dir():
                files[name] = archive.read(entry)
        return files


def has_heading(text, fragment):
    """支持本仓库使用的普通 Markdown 标题和带短横线的章节链接。"""
    return any(
        title.strip().lower().replace(" ", "-") == fragment.lower()
        for title in HEADING.findall(text)
    )


def validate(files):
    missing = REQUIRED - files.keys()
    if missing:
        raise ValueError(f"仓库根目录缺少必需文件，{', '.join(sorted(missing))}")
    texts = {}
    for name, data in files.items():
        try:
            text = data.decode("utf-8")
        except UnicodeDecodeError as error:
            raise ValueError(f"{name} 不是有效的 UTF-8 文本") from error
        if text.startswith("\ufeff") or "\x00" in text:
            raise ValueError(f"{name} 含 BOM 或空字符，请使用 UTF-8 无 BOM 文本")
        # 直接读取字节时 Python 不会转换换行符，需避免标题末尾残留回车。
        texts[name] = text.replace("\r\n", "\n").replace("\r", "\n")
    for name, value in texts.items():
        if not name.endswith(".md"):
            continue
        for link in LINK.findall(value):
            uri = urlsplit(link)
            if uri.scheme in {"https", "http"} and uri.netloc:
                continue
            # 章节可指向本文件。逐级处理上一级目录，禁止越过仓库根目录。
            parts = list(PurePosixPath(name).parent.parts) if uri.path else [name]
            for part in PurePosixPath(unquote(uri.path)).parts:
                if part == "..":
                    if not parts:
                        raise ValueError(f"{name} 的链接越过仓库根目录 {link}")
                    parts.pop()
                else:
                    parts.append(part)
            destination = "/".join(parts)
            if uri.scheme or uri.netloc or destination not in texts:
                raise ValueError(f"{name} 中的本地链接失效 {link}")
            if uri.fragment and destination.endswith(".md") and not has_heading(
                texts[destination], unquote(uri.fragment)
            ):
                raise ValueError(f"{name} 中的章节链接失效 {link}")

    index = json.loads(texts["capabilities.json"])
    if not isinstance(index, dict) or type(index.get("schema_version")) is not int or index["schema_version"] != 1:
        raise ValueError("索引的 schema_version 必须为整数 1")
    routes = index.get("routes")
    capabilities = index.get("capabilities")
    if not isinstance(routes, dict) or not isinstance(capabilities, list) or not capabilities:
        raise ValueError("索引需要 routes 对象和非空的 capabilities 数组")
    for key, route in routes.items():
        if not key or not isinstance(route, str) or "#" not in route:
            raise ValueError(f"路由格式错误，{key}")
        path, heading = route.split("#", 1)
        if not path.endswith(".md") or not heading or not has_heading(texts.get(path, ""), heading):
            raise ValueError(f"找不到路由对应的章节，{route}")

    seen = set()
    ready = 0
    for row in capabilities:
        if not isinstance(row, dict):
            raise ValueError("每项能力必须是 JSON 对象")
        identifier = row.get("id")
        if not isinstance(identifier, str) or not ID.fullmatch(identifier):
            raise ValueError(f"能力 ID 格式错误，{identifier}")
        if identifier in seen:
            raise ValueError(f"能力 ID 重复，{identifier}")
        seen.add(identifier)
        summary = row.get("summary")
        if not isinstance(summary, str) or not summary.strip():
            raise ValueError(f"缺少能力摘要，{identifier}")
        for field in ("trigger", "exclusions"):
            values = row.get(field)
            if not isinstance(values, list) or not values or not all(
                isinstance(value, str) and value.strip() for value in values
            ):
                raise ValueError(f"字段 {field} 需要非空字符串数组，{identifier}")
        # 正式能力必须有独立正文，计划项只能引用已声明的规格路由。
        if row.get("status") == "ready":
            path = row.get("path")
            if ("route" in row or not isinstance(path, str)
                    or not path.startswith("capabilities/") or not path.endswith(".md")
                    or path not in texts or f"`{identifier}`" not in texts[path]):
                raise ValueError(f"能力正文路径或正文中的 ID 无效，{identifier}")
            ready += 1
        elif row.get("status") == "planned":
            route = row.get("route")
            if "path" in row or not isinstance(route, str) or route not in routes:
                raise ValueError(f"计划项路由无效，{identifier}")
        else:
            raise ValueError(f"能力状态无效，{identifier}")
    return len(seen), ready


def self_test():
    files = read_files(Path(__file__).resolve().parents[1])
    validate(files)
    # 在内存中构造跨平台输入和反例，避免改动维护者的工作区。
    spec = files["PROJECT_SPEC.md"].replace(b"\r\n", b"\n")
    validate({**files, "PROJECT_SPEC.md": spec.replace(b"\n", b"\r\n")})
    print("通过  Windows 换行下的章节路由")

    index = json.loads(files["capabilities.json"])
    index["capabilities"].append(index["capabilities"][0])
    cases = {
        "本地链接失效": {"README.md": b"[missing](missing.md)"},
        "章节链接失效": {"README.md": b"[missing](PROJECT_SPEC.md#missing)"},
        "能力 ID 重复": {"capabilities.json": json.dumps(index).encode("utf-8")},
    }
    for expected, replacement in cases.items():
        try:
            validate({**files, **replacement})
        except ValueError as error:
            if expected in str(error):
                print(f"通过  已检出{expected}")
                continue
            raise
        raise ValueError(f"自测未检出{expected}")


def main():
    parser = argparse.ArgumentParser(description=__doc__, add_help=False)
    inputs = parser.add_argument_group("校验目标")
    inputs.add_argument("path", metavar="路径", nargs="?", type=Path, default=".",
                        help="仓库目录或 ZIP 文件，默认使用当前目录")
    options = parser.add_argument_group("选项")
    options.add_argument("-h", "--help", action="help", help="查看使用说明")
    options.add_argument("--self-test", action="store_true", help="用工具所在仓库运行自测")
    args = parser.parse_args()
    try:
        if args.self_test:
            self_test()
        else:
            files = read_files(args.path)
            count, ready = validate(files)
            print(f"通过  {len(files)} 个 UTF-8 文件，{count} 项能力"
                  f"（可用 {ready} 项，计划中 {count - ready} 项）")
    except (OSError, ValueError, BadZipFile) as error:
        print(f"校验失败  {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
