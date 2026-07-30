import sys, os, subprocess, pkgutil
# 先装 pyyaml 如果没有
try:
    import yaml
except Exception as e:
    subprocess.check_call([sys.executable, '-m', 'pip', 'install', 'pyyaml', 'jinja2', '-q'])
    import yaml

sys.path.insert(0, os.path.join(os.path.expanduser('~'), '.trae', 'skills', 'osm-map-generator', 'scripts'))
from build_osm import build_osm
yaml_path = r"F:\vibe coding\波士顿科学\波士顿科学电生理\v3-波士顿科学电生理-OSM战略地图(产品思维版).yaml"
html_path = r"F:\vibe coding\波士顿科学\波士顿科学电生理\v3-波士顿科学电生理-OSM战略地图(产品思维版).html"
build_osm(yaml_path, html_path)
print("✅ OSM地图HTML生成成功")