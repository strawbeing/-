import sys, os, subprocess
try: import yaml
except Exception:
    subprocess.check_call([sys.executable, '-m', 'pip', 'install', 'pyyaml', 'jinja2', '-q'])
    import yaml
sys.path.insert(0, os.path.join(os.path.expanduser('~'), '.trae', 'skills', 'milestone-plan-generator', 'scripts'))
from build_milestone import build_milestone
yaml_path = r"F:\vibe coding\波士顿科学\波士顿科学电生理\v3-波士顿科学电生理-里程碑路线图(产品落地版).yaml"
html_path = r"F:\vibe coding\波士顿科学\波士顿科学电生理\v3-波士顿科学电生理-里程碑路线图(产品落地版).html"
build_milestone(yaml_path, html_path)
print("✅ 里程碑路线图HTML生成成功")