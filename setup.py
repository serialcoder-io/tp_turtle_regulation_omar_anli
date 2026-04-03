from setuptools import find_packages, setup

package_name = 'tp_turtle_regulation_omar_anli'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='serialcoder',
    maintainer_email='serialcoder@todo.todo',
    description='TODO: Package description',
    license='TODO: License declaration',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
        'console_scripts': [
            'set_way_point = tp_turtle_regulation_omar_anli.set_way_point:main',
        ],
    },
)
