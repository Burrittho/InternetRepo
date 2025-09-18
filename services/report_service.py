from jinja2 import Environment, FileSystemLoader
import os

def render_report(data, cambios, fecha):
    env = Environment(loader=FileSystemLoader(os.path.join(os.path.dirname(__file__), '../templates')))
    template = env.get_template('report_template.html')
    return template.render(data=data, cambios=cambios, fecha=fecha)
