import json
import os
from datetime import datetime
from typing import Dict, Any, List


class ResultRecorder:
    def __init__(self, output_dir: str = "reports/results", run_id: str = None):
        self.output_dir = output_dir
        os.makedirs(output_dir, exist_ok=True)

        self.run_id = run_id or datetime.now().strftime("%Y%m%d_%H%M%S")
        self.path = os.path.join(self.output_dir, f"run_{self.run_id}.jsonl")

        # Line-buffered append so completed samples survive mid-run crashes.
        self._file = open(self.path, "a", encoding="utf-8", buffering=1)
        self.buffer: List[Dict[str, Any]] = []

    def save(self, result: Dict[str, Any]):
        self.buffer.append(result)
        self._file.write(json.dumps(result, ensure_ascii=False) + "\n")

    def flush(self) -> str:
        """Flush pending writes to disk and return the output file path."""
        self._file.flush()
        return self.path

    def close(self):
        if not self._file.closed:
            self._file.close()
