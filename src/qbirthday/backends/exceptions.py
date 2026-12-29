"""Backend exceptions"""

from qbirthday.exceptions import QBirthdayError


class BackendError(QBirthdayError):
    """Generic backend error"""


class BackendMissingLibraryError(BackendError):
    """Missing backend library"""

    def __init__(self, lib_name):
        super().__init__(lib_name)
        self.lib_name = lib_name


class BackendReadError(BackendError):
    """Error while reading from file/database"""


class BackendWriteError(BackendError):
    """Error while writing to file/database"""
