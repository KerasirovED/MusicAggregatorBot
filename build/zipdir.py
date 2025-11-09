import os
import pathlib
import zipfile

from util import configure_and_get_logger

LOG = configure_and_get_logger(__name__)

def zipdir(zip: zipfile.ZipFile | str, dir, add_dir_in_zip=False):
    if not isinstance(zip, zipfile.ZipFile):
        zip = zipfile.ZipFile(zip, 'w', zipfile.ZIP_DEFLATED)

    parent = str(pathlib.Path(dir).parent)

    for root, dirs, files in os.walk(dir):
        if root.endswith('__pycache__'):
            LOG.debug('Skip cache folder: ' + root)
            continue

        LOG.debug('Zipping folder: ' + root)

        for file in files:
            arcname = os.path.join(root.replace(parent if add_dir_in_zip else dir, ''), file)
            file_path = os.path.join(root, file)
            LOG.debug('Zipping file ' + file_path + ' with name ' + arcname)
            zip.write(file_path, arcname=arcname)