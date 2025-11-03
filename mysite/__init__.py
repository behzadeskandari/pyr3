from pyramid.config import Configurator

def main(global_config, **settings):
    config = Configurator(settings=settings)
    config.include('pyramid_jinja2')
    config.add_jinja2_renderer('.jinja2')

    # Tell pyramid_jinja2 where your templates live
    config.add_static_view(name='static', path='mysite:static')

    config.add_route('home_page', '/')
    config.add_route('list', '/list')
    config.add_view(
        lambda request: {'site_name': 'MySite'},
        route_name='home_page',
        renderer='templates/home.jinja2'  # relative to mysite package root
    )
    return config.make_wsgi_app()