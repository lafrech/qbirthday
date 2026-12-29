"""Birthday backends"""

import importlib
from collections import namedtuple

from .exceptions import BackendMissingLibraryError

# TODO: translate display names

# Backend description tuple
# id: short name used in settings file
# name: translatable display name
# cls: backend class or None is ImportError
# missing_library: library name for the preferences tooltip or None
BackendDescription = namedtuple(
    "BackendDescription", ["id", "name", "cls", "missing_library"]
)

BACKENDS = []

for module_name in ("csv", "mysql", "lightning"):
    try:
        module = importlib.import_module(f"qbirthday.backends.{module_name}")
    except BackendMissingLibraryError as exc:
        BACKENDS.append(
            BackendDescription(exc.bcknd_id, exc.bcknd_name, None, exc.lib_name)
        )
    else:
        bcknd_id = module.BACKEND_ID
        bcknd_name = module.BACKEND_NAME
        bcknd_cls = module.BACKEND
        BACKENDS.append(BackendDescription(bcknd_id, bcknd_name, bcknd_cls, None))
