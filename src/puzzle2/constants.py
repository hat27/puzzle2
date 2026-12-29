"""Integer return codes for task responses and saved batch results.

Tasks can return e.g. ``{"return_code": constants.RETURNCODE_ERROR}`` after
``from puzzle2 import constants``. Omitting the code defaults to success.
With ``break_on_exceptions``, only success and skipped allow execution to
continue. RETURNCODE_UNSTARTED is a sentinel for callers tracking pending tasks.
"""

RETURNCODE_UNSTARTED = -1
RETURNCODE_SUCCESS = 0
RETURNCODE_ERROR = 1
RETURNCODE_SKIPPED = 2
RETURNCODE_BREAK = 3

# All module failures share code 4 for compatibility with existing jobs.
RETURNCODE_MODULE_IMPORT_ERROR = 4
RETURNCODE_MODULE_NOT_FOUND = RETURNCODE_MODULE_IMPORT_ERROR
RETURNCODE_MODULE_FUNC_MISSING = RETURNCODE_MODULE_IMPORT_ERROR
RETURNCODE_MODULE_EXECUTION_ERROR = RETURNCODE_MODULE_IMPORT_ERROR

RETURNCODE_REQUIRED_KEY_NOT_FOUND = 5
