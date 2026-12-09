"""Собирает index.html из source.html: встраивает фото из img/ прямо в файл,
чтобы сайт открывался без папки img (например, из архива)."""
import base64, re, pathlib
root = pathlib.Path(__file__).parent
html = (root / "source.html").read_text(encoding="utf-8")
def data_uri(m):
    p = root / m.group(1)
    if not p.exists(): return m.group(1)
    return "data:image/jpeg;base64," + base64.b64encode(p.read_bytes()).decode()
html = re.sub(r"(img/[\w\-]+\.jpg)", data_uri, html)
html = html.replace("Исходник сайта.", "СОБРАНО АВТОМАТИЧЕСКИ из source.html — правьте source.html и запускайте build.py.")
(root / "index.html").write_text(html, encoding="utf-8")
print("index.html:", round(len(html) / 1024), "КБ")
