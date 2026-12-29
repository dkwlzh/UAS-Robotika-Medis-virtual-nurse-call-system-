from setuptools import setup

package_name = 'ros2_smart_system'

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
    description='Virtual Nurse Call System',
    license='TODO: License declaration',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
            'patient_call_node = ros2_smart_system.patient_call_node:main',
            'nurse_alert_node = ros2_smart_system.nurse_alert_node:main',
            'nurse_gui = ros2_smart_system.nurse_gui:main',
        ],
    },
)
