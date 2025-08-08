import sys
from pathlib import Path

# Add src to sys.path
src_path = Path(__file__).resolve().parent / "src"
sys.path.append(str(src_path))

from ethio_navigator.main import main

import utils.transport
import utils.session
if __name__ == "__main__":
    main()
