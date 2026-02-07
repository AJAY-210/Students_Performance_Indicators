from setuptools import find_packages, setup
from typing import List

"This funcation reads the requirements.txt file and returns a list of dependencies."
HYPEN_E_DOT = "-e ."
def get_requirements(file_path:str) -> List[str]:
    requirements = []
    with open(file_path) as file_obj:
        requirements=file_obj.readlines()
        requirements=[req.replace("\n","") for req in requirements]

        if HYPEN_E_DOT in requirements:
            requirements.remove(HYPEN_E_DOT)
    return requirements
setup(
    name='Students_Performance_Indicators',
    version='0.1.0',
    author='Ajay_S',
    author_email='ajayselvanathan99@gmail.com',
    description='A package for analyzing and predicting student performance indicators.',
    packages=find_packages(),
    install_requires=get_requirements('requirements.txt')
)
