from pathlib import Path

import yaml
from jinja2 import Template

root_path = Path(__file__).parent.parent
config_path = root_path / "config.yaml"

hadoop_templates_path = root_path / "configs" / "hadoop" / "templates"
hadoop_generated_path = root_path / "configs" / "hadoop" / "generated"

nginx_templates_path = root_path / "configs" / "nginx" / "templates"
nginx_generated_path = root_path / "configs" / "nginx" / "generated"

postgres_templates_path = root_path / "configs" / "postgres" / "templates"
postgres_generated_path = root_path / "configs" / "postgres" / "generated"


with open(config_path) as f:
    config = yaml.safe_load(f)


def parse_xml(templates_path, generated_path, name):
    template_name = f"template_{name}"
    generated_name = f"{name}"

    with open(templates_path / template_name) as f:
        template = Template(f.read())

    output = template.render(config)

    with open(generated_path / generated_name, "w") as f:
        f.write(output)


hadoop_names = [
    "hosts",
    ".profile",
    "jn_.profile",
    "sudoers",
    "hadoop-env.sh",
    "core-site.xml",
    "hdfs-site.xml",
    "mapred-site.xml",
    "yarn-site.xml",
    "workers",
    "hive-site.xml",
]

nginx_names = [
    "nn",
    "snn",
    "dn_nn",
    "dn_00",
    "dn_01",
    "ya",
    "nm_nn",
    "nm_00",
    "nm_01",
    "dh",
]

postgres_names = [
    "postgresql.conf",
    "pg_hba.conf",
]

if __name__ == "__main__":
    for name in hadoop_names:
        parse_xml(
            templates_path=hadoop_templates_path,
            generated_path=hadoop_generated_path,
            name=name,
        )

    for name in nginx_names:
        parse_xml(
            templates_path=nginx_templates_path,
            generated_path=nginx_generated_path,
            name=name,
        )

    for name in postgres_names:
        parse_xml(
            templates_path=postgres_templates_path,
            generated_path=postgres_generated_path,
            name=name,
        )
