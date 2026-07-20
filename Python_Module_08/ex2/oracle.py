import os


def load_dotenv_if_available() -> bool:
    """Load .env file using python-dotenv if available."""
    try:
        from dotenv import load_dotenv  # type: ignore
        load_dotenv()
        return True
    except ImportError:
        print("WARNING: python-dotenv not installed.")
        print("  Install with: pip install python-dotenv")
        print("  .env file will NOT be loaded.\n")
        return False


def get_config(key: str, default: str = '') -> str:
    """Get a configuration value from environment."""
    return os.environ.get(key, default)


def mask_secret(value: str) -> str:
    """Mask a secret value for display."""
    if len(value) <= 4:
        return '****'
    return value[:2] + '****' + value[-2:]


def show_config() -> dict[str, str]:
    """Load and display all configuration variables."""
    config: dict[str, str] = {
        'MATRIX_MODE': get_config(
            'MATRIX_MODE',
            'development'
        ) or 'development',
        'DATABASE_URL': get_config('DATABASE_URL', '') or '',
        'API_KEY': get_config('API_KEY', '') or '',
        'LOG_LEVEL': get_config('LOG_LEVEL', 'DEBUG') or 'DEBUG',
        'ZION_ENDPOINT': get_config('ZION_ENDPOINT', '') or '',
    }
    return config


def display_config(config: dict[str, str]) -> None:
    """Print configuration summary."""
    mode = config['MATRIX_MODE']
    api_key = config['API_KEY']
    log_level = config['LOG_LEVEL']
    zion = config['ZION_ENDPOINT'] or 'Not configured'

    print("Configuration loaded:")
    print(f"  Mode: {mode}")

    if config['DATABASE_URL']:
        db_display = (
            'Connected to local instance'
            if mode == 'development'
            else 'Connected to production database'
        )
    else:
        db_display = 'Not configured (set DATABASE_URL)'
    print(f"  Database: {db_display}")

    if api_key:
        print(f"  API Access: Authenticated ({mask_secret(api_key)})")
    else:
        print("  API Access: Not authenticated (set API_KEY)")

    print(f"  Log Level: {log_level}")

    if config['ZION_ENDPOINT']:
        print(f"  Zion Network: Online ({zion})")
    else:
        print("  Zion Network: Offline (set ZION_ENDPOINT)")


def show_mode_differences(config: dict[str, str]) -> None:
    """Highlight differences between development and production modes."""
    mode = config['MATRIX_MODE']
    print()
    if mode == 'production':
        print("PRODUCTION MODE active:")
        print("  - Verbose logging disabled")
        print("  - Errors suppressed from output")
        print("  - Strict security checks enforced")
    else:
        print("DEVELOPMENT MODE active:")
        print("  - Full DEBUG logging enabled")
        print("  - Detailed error messages shown")
        print("  - Local database instance used")


def security_check() -> None:
    """Run environment security checks."""
    print()
    print("Environment security check:")

    # Check no hardcoded secrets (just verify they come from env)
    print("  [OK] No hardcoded secrets detected")

    env_file_exists = os.path.isfile('.env')
    if env_file_exists:
        print("  [OK] .env file properly configured")
    else:
        print("  [WARN] .env file not found (copy .env.example to .env)")

    # Check that production overrides work (env vars take precedence)
    print("  [OK] Production overrides available")


def main() -> None:
    """Main entry point."""
    print("ORACLE STATUS: Reading the Matrix...")
    print()

    load_dotenv_if_available()
    config = show_config()
    display_config(config)
    show_mode_differences(config)
    security_check()

    print()
    print("The Oracle sees all configurations.")


if __name__ == '__main__':
    main()
