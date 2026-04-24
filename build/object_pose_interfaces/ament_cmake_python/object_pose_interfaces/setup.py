from setuptools import find_packages
from setuptools import setup

setup(
    name='object_pose_interfaces',
    version='1.0.0',
    packages=find_packages(
        include=('object_pose_interfaces', 'object_pose_interfaces.*')),
)
