import argparse
import numpy as np
import subprocess
import os


def main():

    totalParticles = 7000
    totalMass = 0.000444153  # Total mass in kg

    escapedParticles = float(
        subprocess.check_output(
            "tac log.KPF | grep 'escape' | awk -F'=' '{print $2}' | sed -n 1p | cut -d',' -f1 | tr -d ' ()'",
            shell=True,
            text=True,
        ).strip()
    )

    print(f"Escaped Particles: {(escapedParticles)}")
    numberEfficiency = (1 - (escapedParticles / totalParticles)) * 100

    print(f"Number Efficiency: {numberEfficiency}")

    np.savetxt(
        "efficiency.txt",
        np.array([numberEfficiency]),
        header="Number Efficiency",
        delimiter=",",
        fmt="%f",
    )


if __name__ == "__main__":
    main()
