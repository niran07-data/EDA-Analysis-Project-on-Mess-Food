import subprocess
import re


def get_wifi_profiles():
    result = subprocess.run(
        ["netsh", "wlan", "show", "profiles"],
        capture_output=True,
        text=True,
        errors="replace"
    )

    return re.findall(
        r"All User Profile\s*:\s*(.*)",
        result.stdout
    )


def check_wifi_profile(name):
    result = subprocess.run(
        ["netsh", "wlan", "show", "profile",
         f"name={name}"],
        capture_output=True,
        text=True,
        errors="replace"
    )

    return result.stdout


print("===== WIFI PASSWORD AUDIT TOOL =====")

profiles = get_wifi_profiles()

if not profiles:
    print("No saved Wi-Fi profiles found.")
else:
    for i, name in enumerate(profiles, 1):
        print(f"{i}. {name.strip()}")

    try:
        choice = int(input("\nSelect network: "))

        if 1 <= choice <= len(profiles):
            selected = profiles[choice - 1].strip()

            print(f"\nSelected network: {selected}")

            info = check_wifi_profile(selected)

            print("\nProfile details:")
            print(info)

        else:
            print("Invalid selection.")

    except ValueError:
        print("Enter a valid number.")
