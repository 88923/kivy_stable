from __future__ import annotations

import base64
import hashlib
import io
import json
import pathlib
import urllib.request
import zipfile


PACKAGES = (
    "kivy-deps.angle",
    "kivy-deps.sdl3",
    "kivy-deps.sdl3-dev",
)
PYPI_JSON = "https://pypi.org/pypi/{}/json"


def update_record(files: dict[str, bytes], record_name: str) -> None:
    rows = []
    for name, data in sorted(files.items()):
        if name == record_name:
            rows.append(f"{name},,\n")
            continue
        digest = base64.urlsafe_b64encode(
            hashlib.sha256(data).digest()
        ).rstrip(b"=").decode()
        rows.append(f"{name},sha256={digest},{len(data)}\n")
    files[record_name] = "".join(rows).encode()


def retag_wheel(source: bytes, output_name: str) -> bytes:
    with zipfile.ZipFile(io.BytesIO(source)) as source_zip:
        files = {name: source_zip.read(name) for name in source_zip.namelist()}

    wheel_names = [name for name in files if name.endswith(".dist-info/WHEEL")]
    if len(wheel_names) != 1:
        raise RuntimeError(f"Expected one WHEEL file in {output_name}")

    wheel_name = wheel_names[0]
    wheel = files[wheel_name].decode().replace(
        "Tag: cp314-cp314-win_amd64",
        "Tag: cp315-cp315-win_amd64",
    )
    if wheel == files[wheel_name].decode():
        raise RuntimeError(f"CP314 wheel tag not found in {output_name}")
    files[wheel_name] = wheel.encode()

    record_names = [name for name in files if name.endswith(".dist-info/RECORD")]
    if len(record_names) != 1:
        raise RuntimeError(f"Expected one RECORD file in {output_name}")
    update_record(files, record_names[0])

    output = io.BytesIO()
    with zipfile.ZipFile(output, "w", zipfile.ZIP_DEFLATED) as output_zip:
        for name, data in files.items():
            output_zip.writestr(name, data)
    return output.getvalue()


def download_cp314_wheel(package: str) -> tuple[str, bytes]:
    with urllib.request.urlopen(PYPI_JSON.format(package)) as response:
        metadata = json.load(response)

    wheel = next(
        item
        for item in metadata["urls"]
        if item["python_version"] == "cp314"
        and item["packagetype"] == "bdist_wheel"
        and item["filename"].endswith("win_amd64.whl")
    )
    with urllib.request.urlopen(wheel["url"]) as response:
        return wheel["filename"], response.read()


def main() -> None:
    output_dir = pathlib.Path(__file__).resolve().parents[1] / "dist" / "cp315-deps"
    output_dir.mkdir(parents=True, exist_ok=True)

    for package in PACKAGES:
        source_name, source = download_cp314_wheel(package)
        output_name = source_name.replace("cp314-cp314", "cp315-cp315")
        (output_dir / output_name).write_bytes(retag_wheel(source, output_name))
        print(output_name)


if __name__ == "__main__":
    main()
