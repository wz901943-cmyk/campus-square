"""Report import availability; do not silently connect to a default broker."""

import json
import platform
from importlib.metadata import version


def main() -> int:
    print(
        json.dumps(
            {
                "status": "blocked",
                "celery": version("celery"),
                "platform": platform.system(),
                "broker": "not_configured",
                "linux_broker_validation": "not_run",
                "tasks": 0,
            }
        )
    )
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
