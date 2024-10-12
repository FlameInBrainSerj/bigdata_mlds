import yaml
from jinja2 import Template
from pathlib import Path

root_path = Path(__file__).parent.parent
config_path = root_path / "config.yaml"
xml_template_path = root_path / "hadoop_config" / "templates"
xml_generated_path = root_path / "hadoop_config" / "generated"

with open(config_path) as f:
    config = yaml.safe_load(f)


def parse_xml(name):
    template_name = f"template_{name}"
    generated_name = f"{name}"

    with open(xml_template_path / template_name) as f:
        template = Template(f.read())

    output = template.render(config)

    with open(xml_generated_path / generated_name, "w") as f:
        f.write(output)
        


names = [
    "core-site.xml",
    "hdfs-site.xml",
    "mapred-site.xml",
    "yarn-site.xml",
    "workers",
    "hadoop-env.sh",
    ".profile",
]

if __name__ == '__main__':
    for name in names:
        parse_xml(name)
