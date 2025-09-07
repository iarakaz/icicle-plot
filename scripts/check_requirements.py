import pkg_resources
import sys

required_packages = {}

# Read requirements.txt
with open("requirements.txt", "r") as f:
    for line in f:
        line = line.strip()
        if line and not line.startswith("#"):
            package_name = line.split(">=")[0]
            version = line.split(">=")[1]
            required_packages[package_name] = version

def check_requirements():
    missing_packages = []
    outdated_packages = []
    
    for package, required_version in required_packages.items():
        try:
            installed_version = pkg_resources.get_distribution(package).version
            if pkg_resources.parse_version(installed_version) < pkg_resources.parse_version(required_version):
                outdated_packages.append((package, installed_version, required_version))
        except pkg_resources.DistributionNotFound:
            missing_packages.append(package)
    
    return missing_packages, outdated_packages

if __name__ == "__main__":
    print("Checking package requirements...")
    missing, outdated = check_requirements()
    
    if missing:
        print("\nMissing packages:")
        for package in missing:
            print(f"- {package}")
    
    if outdated:
        print("\nOutdated packages:")
        for package, installed_version, required_version in outdated:
            print(f"- {package}: installed={installed_version}, required>={required_version}")
    
    if not missing and not outdated:
        print("All requirements are satisfied!")
        sys.exit(0)
    else:
        print("\nPlease install missing packages and update outdated ones using:")
        print("pip install -r requirements.txt --upgrade")
        sys.exit(1)
