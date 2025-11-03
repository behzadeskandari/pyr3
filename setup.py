from setuptools import setup, find_packages

setup(
    name='mysite',
    version='0.1',
    packages=find_packages(),
    include_package_data=True,
    install_requires=[
        'pyramid',
        'pyramid_jinja2',
    ],
    entry_points={
        'paste.app_factory': [
            'main = mysite:main',
        ],
    },
)