import sys

import ModuleUpdate
import Utils

from .client import launch

ModuleUpdate.update()

if __name__ == "__main__":
    Utils.init_logging("T8Client", exception_logger="Client")
    launch(*sys.argv[1:])
