import json

from scripts.coverage_matrix import EXCLUDE, EXCLUDE_ROCM, FA2_ROCM_COMMIT

FA3_COMMIT = "fa3:e2743ab5b3803bb672b16437ba98a3b1d4576c50"

# FA3 wheels are abi3 (cp39-abi3), so one build covers all non-FT pythons.
# Build FA3 only with Python 3.12 and let the abi3 wheel fill the rest.
FA3_SINGLE_PYTHON_EXCLUDE = [
    {"flash-attn-version": FA3_COMMIT, "python-version": python_version}
    for python_version in ["3.10", "3.11", "3.13", "3.14", "3.15"]
]


LINUX_MATRIX = {
    "flash-attn-version": [
        # "2.6.3",
        # "2.7.4",
        # "2.8.3",
    ],
    "python-version": [
        # "3.10",
        # "3.11",
        "3.12",
        # "3.13",
        # "3.13t",
        # "3.14",
        # "3.14t",
        # "3.15",
        # "3.15t",
    ],
    "torch-version": [
        # "2.5.1",
        # "2.6.0",
        # "2.7.1",
        # "2.8.0",
        # "2.9.1",
        "2.10.0",
        # "2.11.0",
        # "2.12.1",
        # "2.13.0",
        # "2.14.0",
        # "2.15.0",
        # "2.16.0",
    ],
    "cuda-version": [
        # "12.4",
        # "12.6",
        "12.8",
        # "12.9",
        # "13.0",
        # "13.2",
        # "13.4",
        # "13.5",
    ],
}

LINUX_ARM64_MATRIX = {
    "flash-attn-version": [
        "2.8.3",
        FA3_COMMIT,
    ],
    "python-version": [
        "3.10",
        "3.11",
        "3.12",
        "3.13",
        "3.14",
        "3.14t",
        "3.15",
        "3.15t",
    ],
    "torch-version": [
        # "2.12.1",
        # "2.13.0",
        # "2.14.0",
        "2.15.0",
        "2.16.0",
    ],
    "cuda-version": [
        "12.6",
        "13.0",
        "13.2",
        "13.4",
        "13.5",
    ],
}

LINUX_SELF_HOSTED_MATRIX = {
    "flash-attn-version": [
        "2.6.3",
        "2.7.4",
        "2.8.3",
        FA3_COMMIT,
    ],
    "python-version": [
        "3.10",
        "3.11",
        "3.12",
        "3.13",
        "3.14",
        "3.15",
        "3.13t",
        "3.14t",
        "3.15t",
    ],
    "torch-version": [
        # "2.5.1",
        # "2.6.0",
        # "2.7.1",
        # "2.8.0",
        # "2.9.1",
        # "2.10.0",
        # "2.11.0",
        # "2.12.1",
        # "2.13.0",
        # "2.14.0",
        "2.15.0",
        "2.16.0",
    ],
    "cuda-version": [
        # "12.4",
        "12.6",
        # "12.8",
        # "12.9",
        "13.0",
        "13.2",
        "13.4",
        "13.5",
    ],
}

LINUX_ARM64_SELF_HOSTED_MATRIX = {
    "flash-attn-version": [
        # "2.8.3",
        FA3_COMMIT,
    ],
    "python-version": [
        "3.10",
        # "3.11",
        # "3.12",
        # "3.13",
        # "3.13t",
        # "3.14",
        # "3.14t",
        # "3.15",
        # "3.15t",
    ],
    "torch-version": [
        # "2.5.1",
        # "2.6.0",
        # "2.7.1",
        # "2.8.0",
        # "2.9.1",
        # "2.10.0",
        "2.11.0",
        "2.12.1",
        "2.13.0",
        "2.14.0",
        "2.15.0",
        "2.16.0",
    ],
    "cuda-version": [
        # "12.4",
        "12.6",
        # "12.8",
        # "12.9",
        # "13.0",
        # "13.2",
        # "13.4",
        # "13.5",
    ],
}

LINUX_NO_CONTAINER_MATRIX = {
    "flash-attn-version": [
        "2.6.3",
        "2.7.4",
        "2.8.3",
        FA3_COMMIT,
    ],
    "python-version": [
        "3.10",
        "3.11",
        "3.12",
        "3.13",
        "3.14",
        "3.15",
        "3.13t",
        "3.14t",
        "3.15t",
    ],
    "torch-version": [
        # "2.5.1",
        # "2.6.0",
        # "2.7.1",
        # "2.8.0",
        # "2.9.1",
        # "2.10.0",
        "2.11.0",
        "2.12.1",
        "2.13.0",
        "2.14.0",
        "2.15.0",
        "2.16.0",
    ],
    "cuda-version": [
        # "12.4",
        "12.6",
        "12.8",
        # "12.9",
        "13.0",
        "13.2",
        "13.4",
        "13.5",
    ],
}

LINUX_ARM64_NO_CONTAINER_MATRIX = {
    "flash-attn-version": [
        # "2.6.3",
        # "2.7.4",
        # "2.8.3",
        FA3_COMMIT,
    ],
    "python-version": [
        "3.10",
        "3.11",
        "3.12",
        "3.13",
        "3.14",
        "3.15",
        "3.13t",
        "3.14t",
        "3.15t",
    ],
    "torch-version": [
        # "2.5.1",
        # "2.6.0",
        # "2.7.1",
        # "2.8.0",
        "2.9.1",
        "2.10.0",
        "2.11.0",
        "2.12.1",
        "2.13.0",
        "2.14.0",
        "2.15.0",
        "2.16.0",
    ],
    "cuda-version": [
        # "12.4",
        "12.6",
        "12.8",
        # "12.9",
        "13.0",
        "13.2",
        "13.4",
        "13.5",
    ],
}

# ROCm (AMD GPU) wheels on the self-hosted no-container runner. FA2 only; the
# accelerator axis is rocm-version and its exclude list is EXCLUDE_ROCM. One
# cell takes about 2h50m on the 32-thread runner and 7h20m on the 16-thread one.
#
# "gpu-archs" is not a matrix axis: every cell of this matrix bundles the same
# set of GPU targets into one wheel (device code is generated once per arch,
# so build time scales with the number of entries). It must stay within the
# allowed_archs of the pinned flash-attn version; 2.8.3 allows exactly these
# three, upstream main also allows the RDNA gfx11xx / gfx12xx targets.
LINUX_ROCM_MATRIX = {
    "flash-attn-version": [
        # "2.8.3",  # CDNA only: gfx90a;gfx942;gfx950
        FA2_ROCM_COMMIT,
    ],
    "python-version": [
        "3.10",
        "3.11",
        "3.12",
        "3.13",
        "3.14",
        "3.15",
    ],
    "torch-version": [
        # "2.10.0",  # released in v1.4.0
        # "2.11.0",  # released in v1.3.0
        # "2.12.1",  # released in v1.2.0
        # "2.13.0",  # released in v1.1.0
        # "2.14.0",  # released in v1.0.0
        # "2.15.0",  # released in v1.7.0
        "2.16.0",
    ],
    # The oldest ROCm version PyTorch publishes for the torch above; one build
    # covers the newer ones too (ADR 0005), so this axis never holds more than
    # one entry.
    "rocm-version": [
        # "7.0",
        # "7.1",
        # "7.2",
        # "7.14",
        # "10.0",
        "10.1",
        # "10.2",
    ],
    # Every arch the pinned version allows, bundled into one wheel.
    # 10 archs take ~9h per cell on the 32-thread self-hosted runner.
    "gpu-archs": "gfx90a;gfx942;gfx950;gfx1100;gfx1101;gfx1102;gfx1150;gfx1151;gfx1200;gfx1201",
}

WINDOWS_MATRIX = {
    "flash-attn-version": [
        "2.8.3",
        # FA3_COMMIT,  # built in v1.6.0
    ],
    "python-version": [
        "3.10",
        "3.11",
        "3.12",
        "3.13",
        "3.14",
        "3.15",
    ],
    "torch-version": [
        # "2.5.1",
        # "2.6.0",
        # "2.7.1",
        # "2.8.0",
        # "2.9.1",
        # "2.10.0",
        # "2.11.0",
        # "2.12.1",
        # "2.13.0",
        # "2.14.0",
        "2.15.0",
        "2.16.0",
    ],
    "cuda-version": [
        # "12.4",
        # "12.6",
        # "12.8",
        # "12.9",
        # "13.0",
        # "13.2",  # built in v1.6.0
        "13.4",
        "13.5",
    ],
}

WINDOWS_CODEBUILD_MATRIX = {
    "flash-attn-version": [
        # "2.6.3",
        # "2.7.4.post1",
        "2.8.3",
    ],
    "python-version": [
        # "3.10",
        # "3.11",
        "3.12",
        # "3.13",
    ],
    "torch-version": [
        "2.9.1",
        # "2.10.0",
        # "2.11.0",
        # "2.12.1",
        # "2.13.0",
        # "2.14.0",
        # "2.15.0",
        # "2.16.0",
    ],
    "cuda-version": [
        "12.8",
        # "13.0",
        # "13.2",
        # "13.4",
        # "13.5",
    ],
}

WINDOWS_SELF_HOSTED_MATRIX = {
    "flash-attn-version": [
        "2.8.3",
        FA3_COMMIT,
    ],
    "python-version": [
        "3.10",
        "3.11",
        "3.12",
        "3.13",
        "3.14",
        "3.15",
        # "3.13t",  # torch 2.12.1 and later no longer publish cp313t wheels
        # "3.14t" / "3.15t",  # Excluded: torch 2.12.x's setuptools/cpp_extension cannot
        # resolve the free-threaded import library on Windows
        # (LNK1104: python314.lib vs python314t.lib). Re-enable once PyTorch
        # / setuptools handle this for free-threaded CPython on Windows.
    ],
    "torch-version": [
        # "2.5.1",
        # "2.6.0",
        # "2.7.1",
        # "2.8.0",
        # "2.9.1",
        # "2.10.0",
        # "2.11.0",
        "2.12.1",
        "2.13.0",
        "2.14.0",
        "2.15.0",
        "2.16.0",
    ],
    "cuda-version": [
        # "12.4",
        "12.6",
        # "12.8",
        # "12.9",
        "13.0",
        "13.2",
        "13.4",
        "13.5",
    ],
}


def main():
    print(
        json.dumps(
            {
                "linux": False,
                # "linux": LINUX_MATRIX,
                #
                "linux_arm64": False,
                # "linux_arm64": LINUX_ARM64_MATRIX,
                #
                "linux_self_hosted": False,
                # "linux_self_hosted": LINUX_SELF_HOSTED_MATRIX,
                #
                "linux_arm64_self_hosted": False,
                # "linux_arm64_self_hosted": LINUX_ARM64_SELF_HOSTED_MATRIX,
                #
                "linux_no_container": False,
                # "linux_no_container": LINUX_NO_CONTAINER_MATRIX,
                #
                "linux_arm64_no_container": False,
                # "linux_arm64_no_container": LINUX_ARM64_NO_CONTAINER_MATRIX,
                #
                # "linux_rocm": False,
                "linux_rocm": LINUX_ROCM_MATRIX,
                #
                "windows": False,
                # "windows": WINDOWS_MATRIX,
                #
                "windows_self_hosted": False,
                # "windows_self_hosted": WINDOWS_SELF_HOSTED_MATRIX,
                #
                "windows_code_build": False,
                # "windows_code_build": WINDOWS_CODEBUILD_MATRIX,
                #
                "exclude": EXCLUDE + FA3_SINGLE_PYTHON_EXCLUDE,
                "exclude_rocm": EXCLUDE_ROCM,
            }
        )
    )


if __name__ == "__main__":
    main()
