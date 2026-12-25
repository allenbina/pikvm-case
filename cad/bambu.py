"""Bambu Studio project files for the A1 mini (0.4 nozzle), settings included.

Run cad/prints.py first, then from the repo root:
    .venv\\Scripts\\python cad\\bambu.py
Add job names to make only those, for example: bambu.py screen-test
Needs Bambu Studio installed. Writes out/print/*.3mf. Bambu Studio slices each
one as a check, so a file that does not slice is reported.
"""

import json
import subprocess
import sys
import zipfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

STUDIO = Path(r"C:\Program Files\Bambu Studio")
PROFILES = STUDIO / "resources" / "profiles" / "BBL"
DIR = Path(__file__).resolve().parent.parent / "out" / "print"
WORK = DIR.parent / "bambu"

MACHINE = "Bambu Lab A1 mini 0.4 nozzle"
PROCESS = "0.20mm Standard @BBL A1M"
FILAMENTS = {"PLA": "Bambu PLA Basic @BBL A1M", "PETG": "Generic PETG @BBL A1M"}
CHANGES = {"wall_loops": "4", "sparse_infill_density": "25%", "enable_support": "0"}
# The plate has posts on both faces. Supports only fill the gap between the
# plate and the bed, so they never touch the Pico holder.
SUPPORT = {"enable_support": "1", "support_type": "normal(auto)",
           "support_on_build_plate_only": "1", "brim_type": "outer_only", "brim_width": "4"}
JOBS = {"screw-test": (["0-*.stl"], {}),
        "plate-6-32": (["1-middle-plate-6-32.stl", "1-clamps.stl"], SUPPORT),
        "plate-M3": (["1-middle-plate-M3.stl", "1-clamps.stl"], SUPPORT),
        "screen-test": (["4-*.stl"], {}),
        "bottom-cover": (["5-*.stl"], {}),
        "laptop-hook": (["6-*.stl"], {"brim_type": "outer_only", "brim_width": "4"}),
        "fit-tests": (["2-*.stl", "3-*.stl"], {})}


def preset(kind, name):
    """A built-in preset with everything it inherits filled in."""
    own = json.loads((PROFILES / kind / f"{name}.json").read_text(encoding="utf-8"))
    full = preset(kind, own["inherits"]) if own.get("inherits") else {}
    for extra in own.get("include", []):
        full.update({k: v for k, v in preset(kind, extra).items()
                     if k not in ("name", "type", "from", "instantiation")})
    full.update(own)
    return full


def save(name, data):
    path = WORK / f"{name}.json"
    path.write_text(json.dumps(data, indent=1), encoding="utf-8")
    return str(path)


def mark_changes(src, dst, changes):
    """List our changed settings in the project, or Bambu Studio may treat
    them as its own defaults and reset them."""
    default = preset("process", PROCESS)
    changed = ";".join(sorted(k for k, v in changes.items() if default.get(k) != v))
    name = "Metadata/project_settings.config"
    with zipfile.ZipFile(src) as a, zipfile.ZipFile(dst, "w", zipfile.ZIP_DEFLATED) as b:
        for item in a.infolist():
            body = a.read(item)
            if item.filename == name:
                config = json.loads(body)
                config["different_settings_to_system"][0] = changed
                body = json.dumps(config, indent=4).encode()
            b.writestr(item, body)


def make(job, plastic):
    out = DIR / f"{job}-{plastic}.3mf"
    out.unlink(missing_ok=True)
    data = WORK / f"{job}-{plastic}"
    data.mkdir(exist_ok=True)
    patterns, extra = JOBS[job]
    changes = CHANGES | extra
    process = save(f"process-{job}-{plastic}", preset("process", PROCESS) | changes)
    stls = [str(f) for pattern in patterns for f in sorted(DIR.glob(pattern))]
    run = subprocess.run(
        [str(STUDIO / "bambu-studio.exe"), "--debug", "2", "--datadir", str(data),
         "--load-settings", f"{WORK / 'machine.json'};{process}",
         "--load-filaments", str(WORK / f"{plastic}.json"),
         "--curr-bed-type", "Textured PEI Plate", "--arrange", "1", "--orient", "0",
         "--slice", "0", "--outputdir", str(data), "--export-3mf", out.name, *stls],
        capture_output=True, text=True, errors="replace", timeout=100,
        stdin=subprocess.DEVNULL)
    if (data / out.name).exists():
        mark_changes(data / out.name, out, changes)
    return out, run.returncode, (run.stdout + run.stderr)[-1500:]


def main():
    WORK.mkdir(parents=True, exist_ok=True)
    save("machine", preset("machine", MACHINE))
    for plastic, name in FILAMENTS.items():
        save(plastic, preset("filament", name))
    with ThreadPoolExecutor(2) as pool:
        jobs = [pool.submit(make, j, p) for j in sys.argv[1:] or JOBS for p in FILAMENTS]
        for job in jobs:
            out, code, log = job.result()
            good = code == 0 and out.exists()
            print(f"{out.name}: {'sliced ok' if good else f'FAILED ({code})'}")
            if not good:
                print(log)


if __name__ == "__main__":
    main()
