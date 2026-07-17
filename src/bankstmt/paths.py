#!/usr/bin/env python3
# transform a list of strings into a list of files


from pathlib import Path
from typing import List


def list_paths(path_arg_list : List[str]) -> List[Path] :
    """
    iterate over a list of path arguments and expand if necessary
    """
    paths = []
    for pattern in path_arg_list:
        p = Path(pattern)
        if any(c in pattern for c in "*?[]~"):
            paths.extend(Path().glob(pattern))
        else:
            paths.append(p)
    return paths
