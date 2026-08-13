import subprocess
import pathlib

repo = pathlib.Path("xmrig")

if not repo.exists():
    subprocess.run([
        "git", "clone",
        "https://github.com/xmrig/xmrig.git"
    ], check=True)

build = repo / "build"
build.mkdir(exist_ok=True)

subprocess.run(
    ["cmake", ".."],
    cwd=build,
    check=True,
)

subprocess.run(
    ["cmake", "--build", ".", "--config", "Release"],
    cwd=build,
    check=True,
)