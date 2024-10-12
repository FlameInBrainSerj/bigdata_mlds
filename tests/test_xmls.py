import yaml
from jinja2 import Template
from pathlib import Path

root_path = Path(__file__).parent.parent
config_path = root_path / 'config.yaml'
xml_template_path = root_path / 'xmls' / 'templates'
xml_generated_path = root_path / 'xmls' / 'generated'

name = 'core-site'

template_name = f'template_{name}.xml'
generated_name = f'{name}.xml'




with open(config_path) as f:
    config = yaml.safe_load(f)

with open(xml_template_path / template_name) as f:
    template = Template(f.read())

output = template.render(config)

with open(xml_generated_path / generated_name, 'w') as f:
    f.write(output)

print("XML with config variables generated!")
