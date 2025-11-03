from pyramid.view import view_config

@view_config(route_name='home', renderer='home.jinja2')
def home_view(request):
    return {'project': 'My Modular Pyramid Project'}


@view_config(route_name="list",renderer="templates/list.jinja2")
def  list(request):
    return dict()