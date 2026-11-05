from setuptools import find_packages, setup

setup(name="st_visitor_mgmt", packages=find_packages(include=["visitor_management*", "st_visitor_mgmt*"]), include_package_data=True)
