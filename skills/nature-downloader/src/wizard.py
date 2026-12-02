"""Configuration wizard module.

A seven-step interactive configuration flow, driven by the AI. Each step returns a
prompt for the user and validates the answer it receives.

Usage (called by the AI):
    from wizard import Wizard
    w = Wizard()
    # Step 1
    prompt = w.start()                # the question to put to the user
    # after the user answers
    result = w.handle_step1(user_input)
    # result = {"next": "step2"|"retry"|"done", "prompt": str, "data": dict}

The distributed package ships no institution presets; institution names and entry
points are supplied by the user at runtime.
"""

from __future__ import annotations

from datetime import datetime
from typing import Any, Optional
from urllib.parse import parse_qs, urlparse

from config import save_config, backup_config, delete_config, CONFIG_FILE
from schools_loader import match_school, list_school_names
from validators import (
    KNOWN_DATABASES,
    validate_carsi_entry,
    validate_ezproxy_url,
    validate_libraries,
    validate_school_name,
    validate_sso_domain,
)


def infer_access_from_url(url: str) -> dict[str, Any]:
    """Infer the likely library access route from a user-provided resource URL."""
    raw_url = url.strip()
    parsed = urlparse(raw_url if "://" in raw_url else f"https://{raw_url}")
    host = parsed.netloc.lower()
    path = parsed.path.lower()
    query = parse_qs(parsed.query)
    service = query.get("service", [""])[0]
    service_host = urlparse(service).netloc.lower() if service else ""

    result: dict[str, Any] = {
        "resource_entry": raw_url,
        "entry_host": host,
        "entry_type": "resource_entry",
        "auth_type": "custom",
        "sso_domain": host,
        "service_host": service_host or None,
        "institution_hint": None,
        "notes": "",
    }

    if "metaersp" in host or "metaauth" in host:
        result.update(
            {
                "entry_type": "resource_portal",
                "auth_type": "cas",
                "sso_domain": host,
                "institution_hint": host.split(".", 1)[0] if "." in host else None,
                "notes": "Resource aggregation portal; enter here first and let the portal redirect to single sign-on when needed.",
            }
        )
    elif "/authserver/login" in path or host.startswith("cas."):
        hint = None
        if service_host:
            service_parts = urlparse(service).path.strip("/").split("/")
            if len(service_parts) >= 2:
                hint = service_parts[1]
        result.update(
            {
                "entry_type": "cas_login",
                "auth_type": "cas",
                "sso_domain": host,
                "institution_hint": hint,
                "notes": "CAS login entry point; when service points at an aggregation platform, return there to reach the databases.",
            }
        )
    elif "ezproxy" in host or "libproxy" in host:
        result.update({"entry_type": "ezproxy", "auth_type": "custom", "notes": "Library remote-access proxy entry point."})
    elif "webvpn" in host or "vpn" in host:
        result.update({"entry_type": "webvpn", "auth_type": "custom", "notes": "WebVPN entry point."})
    elif "shibboleth" in path or "carsi" in host:
        result.update({"entry_type": "carsi", "auth_type": "sso", "notes": "CARSI/Shibboleth institutional authentication entry point."})

    return result


class Wizard:
    """Configuration wizard state machine.

    State transitions:
        step1 (institution) ->
            preset matched  -> step4 (confirm databases) -> step6 (self-check) -> step7 (save)
            no match        -> step2 (CARSI check) -> step3 (SSO domain) -> step4 -> step6 -> step7
                                                   or step5 (EZproxy) -> step6 -> step7
    """

    def __init__(self) -> None:
        self.state: str = "step1"
        self.data: dict[str, Any] = {}
        self.matched_preset: Optional[dict[str, Any]] = None

    # ===== Step 1: ask for the institution =====
    def start(self) -> str:
        """Return the first prompt."""
        self.state = "step1"
        return (
            "Hello! I am the literature download assistant. The first run needs your "
            "library resource entry point configured once.\n\n"
            "Please send the link you normally use to reach your library's electronic "
            "resources or databases.\n"
            "It can be a resource portal, a database list, a Web of Science entry point, "
            "a specific database detail page, or the link that redirects to single sign-on.\n\n"
            "I will infer the authorization route (CAS / CARSI / EZproxy / WebVPN / "
            "aggregation portal) from that link; the distributed package contains no "
            "built-in institution names or authentication addresses."
        )

    def handle_step1(self, user_input: str) -> dict[str, Any]:
        """Handle the resource entry link; non-URL input falls back to preset lookup by name."""
        value = user_input.strip()
        if not value:
            return {"next": "retry", "prompt": "Input cannot be empty. Paste your library electronic-resource or database entry link:"}

        if "://" in value or "." in value:
            inferred = infer_access_from_url(value)
            self.data.update(inferred)
            self.data["school_name"] = inferred.get("institution_hint") or inferred["entry_host"]
            self.data["source"] = "resource_url"
            self.data["auth_type"] = inferred["auth_type"]
            self.data["sso_domain"] = inferred["sso_domain"]
            self.data["carsi_entry"] = inferred["resource_entry"]
            self.data["libraries"] = ["Web of Science", "ScienceDirect", "Springer", "IEEE Xplore", "CNKI", "ACS"]
            self.data["notes"] = inferred.get("notes", "")
            self.data["discovery"] = {"resource_entry_url": inferred["resource_entry"]}
            if inferred["entry_type"] == "resource_portal":
                self.data["discovery"]["resource_portal_url"] = inferred["resource_entry"]
            if inferred.get("service_host"):
                self.data["discovery"]["auth_service_host"] = inferred["service_host"]

            self.state = "step4"
            return {
                "next": "step4",
                "prompt": (
                    "Authorization route inferred from the resource link:\n"
                    f"  Entry type: {inferred['entry_type']}\n"
                    f"  Auth type: {inferred['auth_type']}\n"
                    f"  SSO domain: {inferred['sso_domain']}\n"
                    f"  Resource entry: {inferred['resource_entry']}\n\n"
                    "Use this configuration for now?\n"
                    "  1. Confirm and continue to the self-check\n"
                    "  2. I want to adjust the database list\n"
                    "  3. Switch to manual configuration"
                ),
                "data": {"inferred": inferred},
            }

        name = value

        ok, msg = validate_school_name(name)
        if not ok:
            return {"next": "retry", "prompt": f"{msg}. Re-enter the resource link or institution name:"}

        # look up the preset library
        preset = match_school(name)
        if preset:
            self.matched_preset = preset
            self.data["school_name"] = preset["name"]
            self.data["source"] = "preset"

            # prefill from the preset
            auth = preset.get("auth", {})
            self.data["auth_type"] = auth.get("type", "cas")
            self.data["sso_domain"] = auth.get("sso_domain", "")
            self.data["carsi_entry"] = auth.get("carsi_entry", "")
            self.data["libraries"] = preset.get("libraries", [])
            self.data["notes"] = preset.get("notes", "")

            self.state = "step4"
            return {
                "next": "step4",
                "prompt": (
                    f"Matched preset institution: {preset['name']}\n"
                    f"  Auth type: {auth.get('type', 'unknown')}\n"
                    f"  SSO domain: {auth.get('sso_domain', 'unknown')}\n"
                    f"  CARSI entry: {auth.get('carsi_entry', 'not configured')}\n"
                    f"  Preset databases: {', '.join(preset.get('libraries', []))}\n\n"
                    "Use this configuration?\n"
                    "  1. Confirm and finish configuration\n"
                    "  2. I want to adjust the database list\n"
                    "  3. That is not my institution, let me re-enter"
                ),
                "data": {"matched": preset["name"]},
            }

        # no preset matched: fall through to guided setup
        self.data["school_name"] = name
        self.data["source"] = "manual"
        self.state = "step2"
        return {
            "next": "step2",
            "prompt": (
                f"No preset matched \"{name}\"; starting the guided configuration wizard.\n\n"
                "Step 2: Is your institution part of the CARSI federation?\n"
                "(CARSI is a federated single sign-on for universities; look it up at "
                "https://www.carsi.edu.cn/)\n\n"
                "  1. Yes, we are on CARSI\n"
                "  2. No or unsure, use library remote access (EZproxy)\n"
                "  3. Neither, I connect to the campus network over VPN"
            ),
        }

    # ===== Step 2: CARSI check =====
    def handle_step2(self, user_input: str) -> dict[str, Any]:
        """Handle the CARSI choice."""
        choice = user_input.strip()
        if choice == "1":
            self.data["use_carsi"] = True
            self.state = "step2b"
            return {
                "next": "step2b",
                "prompt": (
                    "Paste your institution's CARSI entry URL.\n"
                    "(Find it in the member list at https://www.carsi.edu.cn/, for example "
                    "https://login.university.example/idp/shibboleth; use your own "
                    "institution's actual entry point.)\n\n"
                    "If you cannot find it, type \"skip\" to leave it blank and fill it in later."
                ),
            }
        elif choice == "2":
            self.data["use_carsi"] = False
            self.state = "step3"
            return {
                "next": "step3",
                "prompt": (
                    "You chose library remote access (EZproxy).\n\n"
                    "Step 3: Enter your institution's single sign-on domain.\n"
                    "(For example login.university.example; use your institution's actual page.)"
                ),
            }
        elif choice == "3":
            self.data["use_carsi"] = False
            self.data["use_vpn"] = True
            self.state = "step3"
            return {
                "next": "step3",
                "prompt": (
                    "Understood, using the VPN route.\n"
                    "Connect to the campus VPN first, then enter your institution's single "
                    "sign-on domain.\n"
                    "(For example login.university.example; use your institution's actual domain.)"
                ),
            }
        return {"next": "retry", "prompt": "Please enter 1, 2, or 3:"}

    # ===== Step 2b: CARSI entry URL =====
    def handle_step2b(self, user_input: str) -> dict[str, Any]:
        """Handle the CARSI entry URL input."""
        url = user_input.strip()
        # the escape is the Chinese answer for "skip", still accepted
        if url in ("\u8df3\u8fc7", "skip", ""):
            self.data["carsi_entry"] = ""
            self.state = "step3"
            return {
                "next": "step3",
                "prompt": (
                    "CARSI entry skipped (you can add it later).\n\n"
                    "Step 3: Enter your institution's single sign-on domain.\n"
                    "(For example login.university.example; use your institution's actual domain.)"
                ),
            }

        ok, msg = validate_carsi_entry(url)
        if not ok:
            return {
                "next": "retry",
                "prompt": f"{msg}\n\nRe-enter the CARSI entry URL, or type \"skip\" to leave it blank:",
            }

        self.data["carsi_entry"] = url
        self.state = "step3"
        return {
            "next": "step3",
            "prompt": (
                f"CARSI entry verified.\n\n"
                "Step 3: Enter your institution's single sign-on domain.\n"
                "(For example login.university.example; use your institution's actual domain.)"
            ),
        }

    # ===== Step 3: SSO domain =====
    def handle_step3(self, user_input: str) -> dict[str, Any]:
        """Handle the SSO domain input."""
        domain = user_input.strip()
        if not domain:
            return {"next": "retry", "prompt": "The domain cannot be empty. Please re-enter:"}

        ok, msg = validate_sso_domain(domain)
        if not ok:
            return {
                "next": "retry",
                "prompt": f"{msg}\n\nRe-enter your institution's SSO domain (such as login.university.example):",
            }

        self.data["sso_domain"] = domain.split("://")[-1].split("/")[0]
        # default auth_type to cas when it has not been set
        if "auth_type" not in self.data:
            self.data["auth_type"] = "cas"

        # EZproxy route
        if not self.data.get("use_carsi", True) and not self.data.get("use_vpn"):
            self.state = "step5"
            return {
                "next": "step5",
                "prompt": (
                    f"SSO domain verified: {msg}\n\n"
                    "Step 5: Enter your library's EZproxy login address.\n"
                    "(Tip: EZproxy usually requires enabling remote access on the library "
                    "website first.)\n\n"
                    "If you are unsure, type \"skip\" and add it later."
                ),
            }

        self.state = "step4"
        return {
            "next": "step4",
            "prompt": (
                f"SSO domain verified: {msg}\n\n"
                "Step 4: Which databases do you usually download from?\n"
                f"Options: {', '.join(KNOWN_DATABASES[:10])} ...\n\n"
                "Enter the database names, separated by commas or spaces:"
            ),
        }

    # ===== Step 4: database multi-select =====
    def handle_step4(self, user_input: str) -> dict[str, Any]:
        """Handle the database selection."""
        # the escapes are the Chinese answers for "confirm" and "fine", still accepted
        if user_input.strip().lower() in ("\u786e\u8ba4", "confirm", "1", "ok", "yes", "\u597d"):
            # confirmation path for a matched preset
            if not self.data.get("libraries"):
                return {"next": "retry", "prompt": "Enter the database names:"}
        else:
            # parse the input
            libs = [s.strip() for s in user_input.replace(",", " ").split() if s.strip()]
            if libs:
                self.data["libraries"] = libs

        ok, msg = validate_libraries(self.data.get("libraries", []))
        if not ok:
            return {"next": "retry", "prompt": f"{msg}. Please re-enter:"}

        self.state = "step6"
        return {
            "next": "step6",
            "prompt": (
                f"Recorded {len(self.data['libraries'])} databases.\n\n"
                "Step 6: running the connectivity self-check..."
            ),
        }

    # ===== Step 5: EZproxy address =====
    def handle_step5(self, user_input: str) -> dict[str, Any]:
        """Handle the EZproxy address input."""
        url = user_input.strip()
        # the escape is the Chinese answer for "skip", still accepted
        if url in ("\u8df3\u8fc7", "skip", ""):
            self.data["ezproxy_url"] = None
            self.state = "step4"
            return {
                "next": "step4",
                "prompt": (
                    "EZproxy skipped.\n\n"
                    "Step 4: Which databases do you usually download from?\n"
                    "Enter the database names, separated by commas or spaces:"
                ),
            }

        ok, msg = validate_ezproxy_url(url)
        if not ok:
            return {
                "next": "retry",
                "prompt": f"{msg}\n\nRe-enter the EZproxy address, or type \"skip\":",
            }

        self.data["ezproxy_url"] = url
        self.state = "step4"
        return {
            "next": "step4",
            "prompt": (
                f"EZproxy verified: {msg}\n\n"
                "Step 4: Which databases do you usually download from?\n"
                "Enter the database names, separated by commas or spaces:"
            ),
        }

    # ===== Step 6: connectivity self-check =====
    def handle_step6(self, user_input: str = "") -> dict[str, Any]:
        """Run the connectivity self-check."""
        # deferred import to avoid a circular dependency
        from health_check import health_check, clear_cache

        # save a temporary config before running the self-check
        try:
            temp_config = self._build_config()
        except ValueError as e:
            return {"next": "retry", "prompt": f"Failed to build the configuration: {e}"}

        # temporary save, used by the self-check
        clear_cache()
        save_config(temp_config)
        result = health_check(force=True)

        self.state = "step7"
        details_text = "\n".join(f"  {d}" for d in result.get("details", []))
        if result["ok"]:
            return {
                "next": "step7",
                "prompt": (
                    f"Connectivity self-check passed:\n{details_text}\n\n"
                    "Step 7: Save this configuration?\n  1. Save\n  2. Reconfigure"
                ),
            }
        else:
            suggestions = "\n".join(f"  {s}" for s in result.get("suggestions", []))
            return {
                "next": "step7",
                "prompt": (
                    f"Connectivity self-check did not fully pass:\n{details_text}\n\n"
                    f"{suggestions}\n\n"
                    "Step 7: How should we proceed?\n"
                    "  1. Save anyway (it can be corrected later)\n"
                    "  2. Reconfigure"
                ),
                "data": {"warnings": result.get("details", [])},
            }

    # ===== Step 7: persist =====
    def handle_step7(self, user_input: str) -> dict[str, Any]:
        """Handle the final save confirmation."""
        choice = user_input.strip()
        # the escapes are the Chinese answers for "reconfigure" and "redo", still accepted
        if choice.lower() in ("2", "\u91cd\u65b0\u914d\u7f6e", "\u91cd\u65b0", "reconfigure", "redo"):
            delete_config()
            self.__init__()
            return {"next": "step1", "prompt": self.start()}

        try:
            config = self._build_config()
            # attach warnings, if any
            if self.data.get("warnings"):
                config["_warnings"] = self.data["warnings"]
            path = save_config(config)
            return {
                "next": "done",
                "prompt": (
                    f"Configuration complete for \"{self.data['school_name']}\".\n"
                    f"Config file: {path}\n\n"
                    "You can download literature now. To switch institutions, say "
                    "\"switch institution\" or run \"/reconfig\" at any time."
                ),
                "data": {"school": self.data["school_name"], "path": str(path)},
            }
        except ValueError as e:
            return {"next": "retry", "prompt": f"Save failed: {e}\nCheck the details and try again:"}

    # ===== dispatch =====
    def handle(self, user_input: str) -> dict[str, Any]:
        """Dispatch to the handler for the current state."""
        handlers = {
            "step1": self.handle_step1,
            "step2": self.handle_step2,
            "step2b": self.handle_step2b,
            "step3": self.handle_step3,
            "step4": self.handle_step4,
            "step5": self.handle_step5,
            "step6": self.handle_step6,
            "step7": self.handle_step7,
        }
        handler = handlers.get(self.state)
        if handler is None:
            self.state = "step1"
            return {"next": "step1", "prompt": self.start()}
        return handler(user_input)

    # ===== non-interactive: one-shot configuration from a preset =====
    def configure_from_preset(self, school_name: str) -> dict[str, Any]:
        """One-shot configuration from a preset institution (non-interactive).

        Returns the saved configuration dict on success; raises ValueError on failure.
        """
        preset = match_school(school_name)
        if not preset:
            raise ValueError(f"No preset found for \"{school_name}\"")

        auth = preset.get("auth", {})
        config = {
            "version": 1,
            "school": {
                "name": preset["name"],
                "code": preset.get("aliases", [""])[0] if preset.get("aliases") else None,
                "configured_at": datetime.now().isoformat(),
                "source": "preset",
            },
            "auth": {
                "type": auth.get("type", "cas"),
                "sso_domain": auth.get("sso_domain", ""),
                "carsi_entry": auth.get("carsi_entry") or None,
                "carsi_sp_entity_id": None,
            },
            "proxy": {
                "type": None,
                "ezproxy_url": None,
            },
            "libraries": preset.get("libraries", []),
            "discovery": preset.get("discovery", {}),
            "notes": preset.get("notes", ""),
        }

        path = save_config(config)
        return {"config": config, "path": str(path)}

    # ===== non-interactive: configuration from a resource entry link =====
    def configure_from_resource_url(self, resource_url: str) -> dict[str, Any]:
        """Configure from a library resource portal or authentication URL."""
        inferred = infer_access_from_url(resource_url)
        self.data.update(inferred)
        self.data["school_name"] = inferred.get("institution_hint") or inferred["entry_host"]
        self.data["source"] = "resource_url"
        self.data["auth_type"] = inferred["auth_type"]
        self.data["sso_domain"] = inferred["sso_domain"]
        self.data["carsi_entry"] = inferred["resource_entry"]
        self.data["libraries"] = ["Web of Science", "ScienceDirect", "Springer", "IEEE Xplore", "CNKI", "ACS"]
        self.data["notes"] = inferred.get("notes", "")
        self.data["discovery"] = {"resource_entry_url": inferred["resource_entry"]}
        if inferred["entry_type"] == "resource_portal":
            self.data["discovery"]["resource_portal_url"] = inferred["resource_entry"]
        if inferred.get("service_host"):
            self.data["discovery"]["auth_service_host"] = inferred["service_host"]

        config = self._build_config()
        path = save_config(config)
        return {"config": config, "path": str(path), "inferred": inferred}

    # ===== internal: build the configuration dict =====
    def _build_config(self) -> dict[str, Any]:
        """Build the configuration dict from the data the wizard collected."""
        if not self.data.get("school_name"):
            raise ValueError("Institution name is not set")
        if not self.data.get("sso_domain"):
            raise ValueError("SSO domain is not set")
        if not self.data.get("libraries"):
            raise ValueError("Database list is not set")

        return {
            "version": 1,
            "school": {
                "name": self.data["school_name"],
                "code": None,
                "configured_at": datetime.now().isoformat(),
                "source": self.data.get("source", "manual"),
            },
            "auth": {
                "type": self.data.get("auth_type", "cas"),
                "sso_domain": self.data["sso_domain"],
                "carsi_entry": self.data.get("carsi_entry") or None,
                "carsi_sp_entity_id": None,
            },
            "proxy": {
                "type": "ezproxy" if self.data.get("ezproxy_url") else None,
                "ezproxy_url": self.data.get("ezproxy_url") or None,
            },
            "libraries": self.data["libraries"],
            "discovery": self.data.get("discovery", {}),
            "notes": self.data.get("notes", ""),
        }


if __name__ == "__main__":
    # Non-interactive one-shot configuration example
    w = Wizard()
    try:
        result = w.configure_from_preset("Example University")
        print(f"Configured: {result['config']['school']['name']}")
        print(f"Config file: {result['path']}")
    except ValueError as e:
        print(f"Configuration failed: {e}")
        print(f"Config file path: {CONFIG_FILE}")
