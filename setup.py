from setuptools import setup, find_packages

setup(
    name='md-to-html',
    packages=find_packages(where='src'),
    package_dir={'': 'src'},
    author='yuriteixeirac',
    author_email='yuriteixeirac@proton.me'
)
