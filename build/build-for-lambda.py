import os, zipfile

from build.zipdir import zipdir
from util import create_and_get_build_dir

project_dir = os.path.abspath('')
build_dir = create_and_get_build_dir()

zip_path = os.path.join(build_dir, 'bot.zip')

if os.path.exists(zip_path):
    os.remove(zip_path)

zip = zipfile.ZipFile(zip_path, 'w', zipfile.ZIP_DEFLATED)
zipdir(zip, os.path.join(project_dir, 'bot'), True)
zipdir(zip, os.path.join(project_dir, 'config'), True)
zip.write(os.path.join(project_dir, 'bot.py'), arcname='lambda_function.py')
zip.close()