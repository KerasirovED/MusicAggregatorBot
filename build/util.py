import logging
import os

project_dir = os.path.abspath('')
build_dir = os.path.join(project_dir, '.build')

def create_and_get_build_dir():
    global build_dir

    if not os.path.exists(build_dir):
        os.mkdir(build_dir)

    return build_dir

def configure_and_get_logger(name):
    logging.basicConfig(
        level="INFO",
        format=u'%(filename)s:%(lineno)d #%(levelname)-8s [%(asctime)s] - %(name)s - %(message)s',
    )

    return logging.getLogger(name)