from setuptools import setup

package_name = 'smart_nurse_call'

setup(
    name=package_name,
    version='0.0.0',
    packages=[package_name],
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='erni',
    maintainer_email='erni@todo.todo',
    description='Smart Nurse Call System',
    license='TODO: License declaration',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
            'nurse_alert = smart_nurse_call.nurse_alert:main',
            'nurse_gui = smart_nurse_call.nurse_gui:main',
        ],
    },
)
