#!/usr/bin/env python3
"""Native freedesktop StatusNotifierItem + DBusMenu tray icon for Dhampir.

Uses PyGObject (Gio/GLib) directly on the session D-Bus so Omarchy's top bar
tray (and any SNI-compatible desktop bar) shows Daphne's icon while Dhampir Web
runs in the background. Left-clicking opens Dhampir Web; right-clicking offers
Open Web, Open TUI, Notifications On/Off, and Quit Dhampir completely.
"""

import argparse
import json
import os
import shutil
import signal
import subprocess
import sys
import time

from gi.repository import Gio, GLib

SNI_PATH = "/StatusNotifierItem"
MENU_PATH = "/MenuBar"
WATCHER_BUS = "org.kde.StatusNotifierWatcher"
WATCHER_PATH = "/StatusNotifierWatcher"
WATCHER_IFACE = "org.kde.StatusNotifierWatcher"

SNI_XML = """
<node>
  <interface name="org.kde.StatusNotifierItem">
    <property name="Category" type="s" access="read"/>
    <property name="Id" type="s" access="read"/>
    <property name="Title" type="s" access="read"/>
    <property name="Status" type="s" access="read"/>
    <property name="WindowId" type="i" access="read"/>
    <property name="IconName" type="s" access="read"/>
    <property name="IconThemePath" type="s" access="read"/>
    <property name="ItemIsMenu" type="b" access="read"/>
    <property name="Menu" type="o" access="read"/>
    <property name="ToolTip" type="(sa(iiay)ss)" access="read"/>
    <method name="Activate">
      <arg name="x" type="i" direction="in"/>
      <arg name="y" type="i" direction="in"/>
    </method>
    <method name="SecondaryActivate">
      <arg name="x" type="i" direction="in"/>
      <arg name="y" type="i" direction="in"/>
    </method>
    <method name="ContextMenu">
      <arg name="x" type="i" direction="in"/>
      <arg name="y" type="i" direction="in"/>
    </method>
    <method name="Scroll">
      <arg name="delta" type="i" direction="in"/>
      <arg name="orientation" type="s" direction="in"/>
    </method>
    <signal name="NewTitle"/>
    <signal name="NewIcon"/>
    <signal name="NewToolTip"/>
    <signal name="NewStatus">
      <arg name="status" type="s"/>
    </signal>
  </interface>
</node>
"""

MENU_XML = """
<node>
  <interface name="com.canonical.dbusmenu">
    <property name="Version" type="u" access="read"/>
    <property name="Status" type="s" access="read"/>
    <property name="TextDirection" type="s" access="read"/>
    <property name="IconThemePath" type="as" access="read"/>
    <method name="GetLayout">
      <arg name="parentId" type="i" direction="in"/>
      <arg name="recursionDepth" type="i" direction="in"/>
      <arg name="propertyNames" type="as" direction="in"/>
      <arg name="revision" type="u" direction="out"/>
      <arg name="layout" type="(ia{sv}av)" direction="out"/>
    </method>
    <method name="GetGroupProperties">
      <arg name="ids" type="ai" direction="in"/>
      <arg name="propertyNames" type="as" direction="in"/>
      <arg name="properties" type="a(ia{sv})" direction="out"/>
    </method>
    <method name="GetProperty">
      <arg name="id" type="i" direction="in"/>
      <arg name="name" type="s" direction="in"/>
      <arg name="value" type="v" direction="out"/>
    </method>
    <method name="Event">
      <arg name="id" type="i" direction="in"/>
      <arg name="eventId" type="s" direction="in"/>
      <arg name="data" type="v" direction="in"/>
      <arg name="timestamp" type="u" direction="in"/>
    </method>
    <method name="EventGroup">
      <arg name="events" type="a(isvu)" direction="in"/>
      <arg name="idErrors" type="ai" direction="out"/>
    </method>
    <method name="AboutToShow">
      <arg name="id" type="i" direction="in"/>
      <arg name="needUpdate" type="b" direction="out"/>
    </method>
    <method name="AboutToShowGroup">
      <arg name="ids" type="ai" direction="in"/>
      <arg name="updatesNeeded" type="ai" direction="out"/>
      <arg name="idErrors" type="ai" direction="out"/>
    </method>
    <signal name="ItemsPropertiesUpdated">
      <arg name="updatedProps" type="a(ia{sv})"/>
      <arg name="removedProps" type="a(ias)"/>
    </signal>
    <signal name="LayoutUpdated">
      <arg name="revision" type="u"/>
      <arg name="parent" type="i"/>
    </signal>
  </interface>
</node>
"""


def find_icon_theme_path(data_dir: str) -> str:
    candidates = [
        os.path.expanduser("~/.local/share/icons/hicolor/256x256/apps"),
        os.path.expanduser("~/.local/share/icons/hicolor/512x512/apps"),
        "/usr/share/icons/hicolor/256x256/apps",
        "/usr/share/icons/hicolor/512x512/apps",
        os.path.join(data_dir, "assets"),
        data_dir,
        os.path.expanduser("~/Work/dhampir/share"),
    ]
    for path in candidates:
        if os.path.isfile(os.path.join(path, "dhampir-tray.png")):
            return path
    return ""


def find_dhampir_bin() -> str:
    found = shutil.which("dhampir")
    if found:
        return found
    for path in (
        os.path.expanduser("~/.local/bin/dhampir"),
        os.path.expanduser("~/Work/dhampir/build/dhampir"),
        os.path.expanduser("~/Work/dhampir/dhampir"),
    ):
        if os.path.isfile(path) and os.access(path, os.X_OK):
            return path
    return "dhampir"


def spawn_detached(argv: list[str]) -> None:
    try:
        subprocess.Popen(
            argv,
            stdin=subprocess.DEVNULL,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
            start_new_session=True,
        )
    except OSError:
        pass


class DhampirTray:
    def __init__(self, parent_pid: int, port: int, data_dir: str) -> None:
        self.parent_pid = parent_pid
        self.port = port
        self.data_dir = data_dir
        self.notif_file = os.path.join(data_dir, "notifications")
        self.icon_theme_path = find_icon_theme_path(data_dir)
        self.dhampir_bin = find_dhampir_bin()
        self.revision = 1
        self.conn = None
        self.loop = GLib.MainLoop()
        self.bus_name = f"org.kde.StatusNotifierItem-{os.getpid()}-1"

    def notifications_enabled(self) -> bool:
        try:
            with open(self.notif_file, "r", encoding="utf-8") as f:
                val = f.read().strip().lower()
            return val not in ("off", "false", "0", "no")
        except OSError:
            return True

    def toggle_notifications(self) -> None:
        next_enabled = not self.notifications_enabled()
        try:
            os.makedirs(self.data_dir, exist_ok=True)
            tmp = self.notif_file + ".tmp"
            with open(tmp, "w", encoding="utf-8") as f:
                f.write("on\n" if next_enabled else "off\n")
            os.replace(tmp, self.notif_file)
        except OSError:
            pass
        self.revision += 1
        if self.conn is not None:
            self.conn.emit_signal(
                None,
                MENU_PATH,
                "com.canonical.dbusmenu",
                "LayoutUpdated",
                GLib.Variant("(ui)", (self.revision, 0)),
            )

    def open_web(self) -> None:
        spawn_detached([self.dhampir_bin, "web", "--port", str(self.port)])

    def open_tui(self) -> None:
        if shutil.which("omarchy-launch-tui"):
            spawn_detached(["omarchy-launch-tui", self.dhampir_bin])
        elif shutil.which("xdg-terminal-exec"):
            spawn_detached(["xdg-terminal-exec", "-e", self.dhampir_bin])
        else:
            spawn_detached([self.dhampir_bin])

    def _close_webapp_windows(self) -> None:
        """Close any standalone Dhampir Web app windows on Hyprland / Sway / X11."""
        if shutil.which("hyprctl"):
            try:
                out = subprocess.check_output(
                    ["hyprctl", "clients", "-j"],
                    stderr=subprocess.DEVNULL,
                    timeout=2,
                )
                clients = json.loads(out.decode("utf-8", errors="replace"))
            except Exception:
                clients = []
            for c in clients:
                addr = str(c.get("address") or "")
                if not addr:
                    continue
                cls = str(c.get("class") or "").lower()
                init_cls = str(c.get("initialClass") or "").lower()
                title = str(c.get("title") or "")
                is_dhampir_webapp = (
                    (("127.0.0.1" in cls or "localhost" in cls) and "dhampir" in cls)
                    or (("127.0.0.1" in init_cls or "localhost" in init_cls) and "dhampir" in init_cls)
                    or (
                        title == "Dhampir — Local AI Model Finder"
                        and any(cls.startswith(p) for p in ("chrome-", "chromium-", "brave-", "vivaldi-", "msedge-", "opera-", "helium-"))
                    )
                )
                if is_dhampir_webapp:
                    try:
                        subprocess.run(
                            ["hyprctl", "dispatch", "closewindow", f"address:{addr}"],
                            stdin=subprocess.DEVNULL,
                            stdout=subprocess.DEVNULL,
                            stderr=subprocess.DEVNULL,
                            timeout=2,
                        )
                    except Exception:
                        pass
            return

        if shutil.which("swaymsg"):
            try:
                subprocess.run(
                    ["swaymsg", r'[app_id=".*127\.0\.0\.1.*dhampir.*"] kill'],
                    stdin=subprocess.DEVNULL,
                    stdout=subprocess.DEVNULL,
                    stderr=subprocess.DEVNULL,
                    timeout=2,
                )
            except Exception:
                pass
            return

        if shutil.which("wmctrl"):
            try:
                subprocess.run(
                    ["wmctrl", "-F", "-c", "Dhampir — Local AI Model Finder"],
                    stdin=subprocess.DEVNULL,
                    stdout=subprocess.DEVNULL,
                    stderr=subprocess.DEVNULL,
                    timeout=2,
                )
            except Exception:
                pass

    def _terminate_pid(self, pid: int) -> None:
        if pid <= 1 or pid == os.getpid():
            return
        try:
            os.kill(pid, signal.SIGTERM)
        except (ProcessLookupError, PermissionError):
            return
        deadline = time.monotonic() + 1.2
        while time.monotonic() < deadline:
            try:
                os.kill(pid, 0)
            except ProcessLookupError:
                return
            except PermissionError:
                return
            time.sleep(0.05)
        try:
            os.kill(pid, signal.SIGKILL)
        except (ProcessLookupError, PermissionError):
            pass

    def quit_all(self) -> None:
        self._close_webapp_windows()
        self._terminate_pid(self.parent_pid)
        if shutil.which("omarchy-notification-send"):
            spawn_detached([
                "omarchy-notification-send",
                "--app-name", "Dhampir",
                "-i", "dhampir-web",
                "-u", "low",
                "-t", "3000",
                "--transient",
                "Dhampir closed",
                "Dhampir Web and background server stopped.",
            ])
        self.loop.quit()

    def _menu_item_props(self, item_id: int) -> dict[str, GLib.Variant]:
        if item_id == 0:
            return {"children-display": GLib.Variant("s", "submenu")}
        if item_id == 1:
            return {
                "label": GLib.Variant("s", "Open Dhampir Web"),
                "enabled": GLib.Variant("b", True),
                "visible": GLib.Variant("b", True),
            }
        if item_id == 2:
            return {
                "label": GLib.Variant("s", "Open Dhampir TUI"),
                "enabled": GLib.Variant("b", True),
                "visible": GLib.Variant("b", True),
            }
        if item_id == 3:
            return {
                "type": GLib.Variant("s", "separator"),
                "visible": GLib.Variant("b", True),
            }
        if item_id == 4:
            enabled = self.notifications_enabled()
            return {
                "label": GLib.Variant("s", "Desktop Notifications"),
                "toggle-type": GLib.Variant("s", "checkmark"),
                "toggle-state": GLib.Variant("i", 1 if enabled else 0),
                "enabled": GLib.Variant("b", True),
                "visible": GLib.Variant("b", True),
            }
        if item_id == 5:
            return {
                "type": GLib.Variant("s", "separator"),
                "visible": GLib.Variant("b", True),
            }
        if item_id == 6:
            return {
                "label": GLib.Variant("s", "Quit Dhampir"),
                "enabled": GLib.Variant("b", True),
                "visible": GLib.Variant("b", True),
            }
        return {}

    def _layout_tuple(self, item_id: int, depth: int):
        props = self._menu_item_props(item_id)
        children = []
        if item_id == 0 and depth != 0:
            next_depth = depth - 1 if depth > 0 else -1
            for cid in (1, 2, 3, 4, 5, 6):
                children.append(GLib.Variant("(ia{sv}av)", self._layout_tuple(cid, next_depth)))
        return (item_id, props, children)

    def _handle_sni_call(self, conn, sender, path, iface, method, params, invocation):
        if method in ("Activate", "SecondaryActivate"):
            self.open_web()
            invocation.return_value(None)
        elif method in ("ContextMenu", "Scroll"):
            invocation.return_value(None)
        else:
            invocation.return_dbus_error("org.freedesktop.DBus.Error.UnknownMethod", method)

    def _handle_sni_get_prop(self, conn, sender, path, iface, prop):
        if prop == "Category":
            return GLib.Variant("s", "ApplicationStatus")
        if prop == "Id":
            return GLib.Variant("s", "dhampir")
        if prop == "Title":
            return GLib.Variant("s", "Dhampir Web")
        if prop == "Status":
            return GLib.Variant("s", "Active")
        if prop == "WindowId":
            return GLib.Variant("i", 0)
        if prop == "IconName":
            return GLib.Variant("s", "dhampir-tray")
        if prop == "IconThemePath":
            return GLib.Variant("s", self.icon_theme_path)
        if prop == "ItemIsMenu":
            return GLib.Variant("b", False)
        if prop == "Menu":
            return GLib.Variant("o", MENU_PATH)
        if prop == "ToolTip":
            body = f"Running in background on port {self.port} — click to open, right-click to quit"
            return GLib.Variant("(sa(iiay)ss)", ("dhampir-tray", [], "Dhampir Web", body))
        return None

    def _handle_menu_call(self, conn, sender, path, iface, method, params, invocation):
        if method == "GetLayout":
            parent_id, depth, _prop_names = params.unpack()
            layout_tuple = self._layout_tuple(parent_id, depth)
            invocation.return_value(GLib.Variant("(u(ia{sv}av))", (self.revision, layout_tuple)))
        elif method == "GetGroupProperties":
            ids, _prop_names = params.unpack()
            res = [(i, self._menu_item_props(i)) for i in ids]
            invocation.return_value(GLib.Variant("(a(ia{sv}))", (res,)))
        elif method == "GetProperty":
            item_id, name = params.unpack()
            props = self._menu_item_props(item_id)
            val = props.get(name, GLib.Variant("s", ""))
            invocation.return_value(GLib.Variant("(v)", (val,)))
        elif method == "Event":
            item_id, event_id, _data, _ts = params.unpack()
            if event_id == "clicked":
                if item_id == 1:
                    self.open_web()
                elif item_id == 2:
                    self.open_tui()
                elif item_id == 4:
                    self.toggle_notifications()
                elif item_id == 6:
                    invocation.return_value(None)
                    GLib.idle_add(self.quit_all)
                    return
            invocation.return_value(None)
        elif method == "EventGroup":
            events = params.unpack()[0]
            for item_id, event_id, _data, _ts in events:
                if event_id == "clicked":
                    if item_id == 1:
                        self.open_web()
                    elif item_id == 2:
                        self.open_tui()
                    elif item_id == 4:
                        self.toggle_notifications()
                    elif item_id == 6:
                        invocation.return_value(GLib.Variant("(ai)", ([],)))
                        GLib.idle_add(self.quit_all)
                        return
            invocation.return_value(GLib.Variant("(ai)", ([],)))
        elif method == "AboutToShow":
            invocation.return_value(GLib.Variant("(b)", (False,)))
        elif method == "AboutToShowGroup":
            invocation.return_value(GLib.Variant("(aiai)", ([], [])))
        else:
            invocation.return_dbus_error("org.freedesktop.DBus.Error.UnknownMethod", method)

    def _handle_menu_get_prop(self, conn, sender, path, iface, prop):
        if prop == "Version":
            return GLib.Variant("u", 3)
        if prop == "Status":
            return GLib.Variant("s", "normal")
        if prop == "TextDirection":
            return GLib.Variant("s", "ltr")
        if prop == "IconThemePath":
            paths = [self.icon_theme_path] if self.icon_theme_path else []
            return GLib.Variant("as", paths)
        return None

    def _register_with_watcher(self) -> None:
        if self.conn is None:
            return
        try:
            self.conn.call_sync(
                WATCHER_BUS,
                WATCHER_PATH,
                WATCHER_IFACE,
                "RegisterStatusNotifierItem",
                GLib.Variant("(s)", (self.bus_name,)),
                None,
                Gio.DBusCallFlags.NONE,
                2000,
                None,
            )
        except GLib.Error:
            pass

    def _check_parent_alive(self) -> bool:
        if self.parent_pid <= 1:
            return True
        try:
            os.kill(self.parent_pid, 0)
            return True
        except ProcessLookupError:
            self.loop.quit()
            return False
        except PermissionError:
            return True

    def run(self) -> int:
        try:
            self.conn = Gio.bus_get_sync(Gio.BusType.SESSION, None)
        except GLib.Error:
            return 1

        sni_info = Gio.DBusNodeInfo.new_for_xml(SNI_XML).interfaces[0]
        menu_info = Gio.DBusNodeInfo.new_for_xml(MENU_XML).interfaces[0]

        self.conn.register_object(
            SNI_PATH,
            sni_info,
            self._handle_sni_call,
            self._handle_sni_get_prop,
            None,
        )
        self.conn.register_object(
            MENU_PATH,
            menu_info,
            self._handle_menu_call,
            self._handle_menu_get_prop,
            None,
        )

        # Own a per-port single-instance guard name + the SNI service name.
        guard_name = f"org.dhampir.Tray.p{self.port}"
        Gio.bus_own_name_on_connection(
            self.conn,
            guard_name,
            Gio.BusNameOwnerFlags.NONE,
            None,
            lambda _c, _n: self.loop.quit(),
        )
        Gio.bus_own_name_on_connection(
            self.conn,
            self.bus_name,
            Gio.BusNameOwnerFlags.NONE,
            lambda _c, _n: self._register_with_watcher(),
            None,
        )
        # Re-register automatically if the bar/watcher restarts.
        Gio.bus_watch_name_on_connection(
            self.conn,
            WATCHER_BUS,
            Gio.BusNameWatcherFlags.NONE,
            lambda _c, _n, _o: self._register_with_watcher(),
            None,
        )

        GLib.timeout_add_seconds(2, self._check_parent_alive)
        GLib.unix_signal_add(GLib.PRIORITY_DEFAULT, signal.SIGTERM, lambda: (self.loop.quit(), False)[1])
        GLib.unix_signal_add(GLib.PRIORITY_DEFAULT, signal.SIGINT, lambda: (self.loop.quit(), False)[1])

        self.loop.run()
        return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Dhampir system tray icon")
    parser.add_argument("--pid", type=int, default=0, help="PID of dhampir web server")
    parser.add_argument("--port", type=int, default=7865, help="Port of dhampir web server")
    parser.add_argument(
        "--data-dir",
        default=os.path.join(os.environ.get("XDG_DATA_HOME") or os.path.expanduser("~/.local/share"), "dhampir"),
        help="Dhampir data directory",
    )
    args = parser.parse_args()
    return DhampirTray(args.pid, args.port, args.data_dir).run()


if __name__ == "__main__":
    sys.exit(main())
