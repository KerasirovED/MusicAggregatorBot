from os.path import join
from os import system

from build.zipdir import zipdir
from util import create_and_get_build_dir

layers = (
    # 'sqlalchemy',
    # 'aiogram',
    'yandex-music',
)

build_dir = create_and_get_build_dir()

for layer in layers:
    layer_path = join(build_dir, layer)

    target = join(layer_path, 'python')
    system(f'pip install --target "{target}" "{layer}"')

    zipdir(join(build_dir, f'{layer}.zip'), layer_path)