import sys
import importlib


def check_dependency(package: str) -> tuple[bool, str]:
    """Check if a package is available and return (available, version)."""
    try:
        mod = importlib.import_module(package)
        version: str = getattr(mod, '__version__', 'unknown')
        return True, version
    except ImportError:
        return False, ''


def show_dependency_status() -> dict[str, bool]:
    """Check and display all required dependencies."""
    packages = {
        'pandas': 'Data manipulation',
        'numpy': 'Numerical computation',
        'matplotlib': 'Visualization',
    }

    print("Checking dependencies:")
    available: dict[str, bool] = {}

    for pkg, desc in packages.items():
        ok, version = check_dependency(pkg)
        available[pkg] = ok
        if ok:
            print(f"  [OK] {pkg} ({version}) - {desc} ready")
        else:
            print(f"  [MISSING] {pkg} - {desc} NOT available")

    return available


def show_install_instructions() -> None:
    """Show installation instructions for pip and Poetry."""
    print()
    print("DEPENDENCIES MISSING - Installation instructions:")
    print()
    print("  Using pip:")
    print("    pip install -r requirements.txt")
    print()
    print("  Using Poetry:")
    print("    poetry install")
    print("    poetry run python loading.py")


def compare_package_managers() -> None:
    """Show differences between pip and Poetry."""
    print()
    print("pip vs Poetry comparison:")
    print("  pip:")
    print("    - Installs packages globally or in active venv")
    print("    - Uses requirements.txt for dependency listing")
    print("    - No built-in lock file for transitive deps")
    print("    - Command: pip install -r requirements.txt")
    print()
    print("  Poetry:")
    print("    - Manages its own virtual environment")
    print("    - Uses pyproject.toml (PEP 517/518 standard)")
    print("    - Generates poetry.lock for reproducible installs")
    print("    - Command: poetry install")


def run_analysis() -> None:
    """Run Matrix data analysis using numpy, pandas, and matplotlib."""
    import numpy as np  # type: ignore
    import pandas as pd  # type: ignore
    import matplotlib  # type: ignore
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt  # type: ignore

    print()
    print("Analyzing Matrix data...")

    n_points = 1000
    print(f"Processing {n_points} data points...")

    rng = np.random.default_rng(42)
    timestamps = np.arange(n_points)
    signal = rng.normal(loc=0.0, scale=1.0, size=n_points).cumsum()
    anomalies = rng.integers(0, 2, size=n_points).astype(bool)

    df = pd.DataFrame({
        'timestamp': timestamps,
        'signal': signal,
        'anomaly': anomalies,
    })

    mean_val: float = float(df['signal'].mean())
    std_val: float = float(df['signal'].std())
    anomaly_count: int = int(df['anomaly'].sum())

    print(f"  Signal mean:    {mean_val:.4f}")
    print(f"  Signal std:     {std_val:.4f}")
    print(f"  Anomalies found: {anomaly_count}")

    print("Generating visualization...")

    fig, ax = plt.subplots(figsize=(10, 4))
    ax.plot(df['timestamp'], df['signal'], color='green',
            linewidth=0.8, label='Matrix Signal')
    ax.scatter(
        df.loc[df['anomaly'], 'timestamp'],
        df.loc[df['anomaly'], 'signal'],
        color='red', s=10, zorder=5, label='Anomalies',
    )
    ax.set_title('Matrix Data Analysis')
    ax.set_xlabel('Timestamp')
    ax.set_ylabel('Signal')
    ax.legend()
    fig.tight_layout()

    output_file = 'matrix_analysis.png'
    fig.savefig(output_file)
    plt.close(fig)

    print()
    print("Analysis complete!")
    print(f"Results saved to: {output_file}")


def main() -> None:
    """Main entry point."""
    print("LOADING STATUS: Loading programs...")
    print()

    available = show_dependency_status()
    compare_package_managers()

    if not all(available.values()):
        show_install_instructions()
        sys.exit(1)

    run_analysis()


if __name__ == '__main__':
    main()
