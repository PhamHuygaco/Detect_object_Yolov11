from setuptools import setup, find_packages

package_name = 'object_pose_service'

setup(
    name=package_name,
    version='1.0.0',
    packages=find_packages(),
    data_files=[
        ('share/ament_index/resource_index/packages', ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        ('share/' + package_name + '/launch', ['launch/perception.launch.py']),
        ('share/' + package_name + '/config', ['config/cameras.yaml']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='dev',
    maintainer_email='dev@example.com',
    description='Object 3D center pose detection',
    license='MIT',
    entry_points={
        'console_scripts': [
            'perception_node = object_pose_service.perception_node:main',
        ],
    },
)
