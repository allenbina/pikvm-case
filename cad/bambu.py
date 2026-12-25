"""Bambu Studio project files for the A1 mini (0.4 nozzle), settings included.

Run cad/prints.py first, then from the repo root:
    .venv\\Scripts\\python cad\\bambu.py
Makes the pieces of the case, for SUNLU PLA+ 2.0. Add job names to make only those, and PETG
to make them for that instead, for example: bambu.py screen-test PETG
Needs Bambu Studio installed. Writes out/print/*.3mf. Bambu Studio slices each
one as a check, so a file that does not slice is reported.
"""

import json
import re
import subprocess
import sys
import tempfile
import zipfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

STUDIO = Path(r"C:\Program Files\Bambu Studio")
PROFILES = STUDIO / "resources" / "profiles" / "BBL"
DIR = Path(__file__).resolve().parent.parent / "out" / "print"
WORK = None                # temporary folder, set in main() and deleted at the end

MACHINE = "Bambu Lab A1 mini 0.4 nozzle"
PROCESS = "0.20mm Standard @BBL A1M"
FILAMENTS = {"PLA": "SUNLU PLA+ 2.0 @BBL A1M", "PETG": "Generic PETG @BBL A1M"}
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
        "top-cover": (["7-*.stl", "4-screen-bracket.stl"], {}),
        "fit-tests": (["2-*.stl", "3-*.stl"], {})}

CASE = ("plate-6-32", "screen-test", "bottom-cover", "top-cover", "laptop-hook")


def preset(kind, name):
    """A built-in preset with everything it inherits filled in."""
    own = json.loads(next((PROFILES / kind).rglob(f"{name}.json")).read_text(encoding="utf-8"))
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
    text = "".join(f.read_text(encoding="utf-8", errors="replace") for f in data.glob("*.gcode"))
    time = re.search(r"total estimated time: (.+)", text)
    grams = re.search(r"total filament weight \[g\] : ([\d.]+)", text)
    size = f"{time[1]}, {grams[1]} g" if time and grams else ""
    return out, run.returncode, size, (run.stdout + run.stderr)[-1500:]


def main():
    global WORK
    words = sys.argv[1:]
    plastics = [w for w in words if w in FILAMENTS] or ["PLA"]
    names = [w for w in words if w not in FILAMENTS] or CASE
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as tmp:
        WORK = Path(tmp)
        save("machine", preset("machine", MACHINE))
        for plastic in plastics:
            save(plastic, preset("filament", FILAMENTS[plastic]))
        with ThreadPoolExecutor(2) as pool:
            jobs = [pool.submit(make, j, p) for j in names for p in plastics]
            for job in jobs:
                out, code, size, log = job.result()
                good = code == 0 and out.exists()
                print(f"{out.name}: {f'sliced ok, {size}' if good else f'FAILED ({code})'}")
                if not good:
                    print(log)


if __name__ == "__main__":
    main()
