"""Run from the repository root:  python3 -m unittest discover -s tests/installer -v
(needs bash and git; the Windows installer is run too when PowerShell 7, pwsh, is installed)"""
import json
import os
import re
import shutil
import subprocess
import tempfile
import time
import unittest
import unittest.mock

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
BASH = os.path.join(ROOT, "installer", "install-linux-macos.sh")
PWSH = os.path.join(ROOT, "installer", "install-windows.ps1")
INTL = os.path.join(ROOT, "installer", "intl")


def read(path):
    with open(path, encoding="utf-8") as f:
        return f.read()


def language(code):
    return json.loads(read(os.path.join(INTL, code + ".json")))


class TextTests(unittest.TestCase):
    def test_every_language_has_every_text(self):
        used = set(re.findall(r'\bt "([^"]+)"', read(BASH))) | set(re.findall(r"\bT '([^']+)'", read(PWSH)))
        menu = {f for f in os.listdir(os.path.join(ROOT, "scripts", "esh", "intl")) if f != "en-gb.json"}
        self.assertEqual(set(os.listdir(INTL)), menu)
        for name in sorted(menu):
            with self.subTest(name):
                texts = language(name[:-5])
                self.assertEqual(set(texts), used)
                for english, text in texts.items():
                    self.assertTrue(text.strip())
                    self.assertEqual(re.findall("%.?", text), re.findall("%.?", english), text)
                    self.assertNotRegex(english + text, r'["\\]')      # (the shell script does not unescape)


class InstallTests:
    """The same steps for both installers, from a local git repository."""

    def setUp(self):
        self.dir = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, self.dir, ignore_errors=True)
        self.repo = os.path.join(self.dir, "repo")
        self.home = os.path.join(self.dir, "home")
        self.mpv = os.path.join(self.home, "mpv config")
        self.conf = os.path.join(self.mpv, "script-opts", "esh.conf")
        os.makedirs(self.home)
        for folder in ("scripts", "script-opts", "installer"):
            shutil.copytree(os.path.join(ROOT, folder), os.path.join(self.repo, folder))
        self.git("init", "-q")
        self.commit()
        self.git("tag", "v1.0.9")

    def git(self, *args):
        subprocess.run(["git", "-C", self.repo, "-c", "user.name=t", "-c", "user.email=t@example.com",
                        "-c", "commit.gpgsign=false", *args], check=True)

    def commit(self):
        self.git("add", "-A")
        self.git("commit", "-q", "-m", "t")

    def environment(self, lang="en_US.UTF-8"):
        return {"HOME": self.home, "PATH": os.environ["PATH"], "LANG": lang, "ESH_REPO": self.repo, "TERM": "dumb",
                "LOCALAPPDATA": self.home, "APPDATA": self.home, "POWERSHELL_TELEMETRY_OPTOUT": "1"}

    def run_installer(self, *args, lang="en_US.UTF-8"):
        p = subprocess.run(self.command(*args), env=self.environment(lang), stdin=subprocess.DEVNULL, stdout=subprocess.PIPE,
                           stderr=subprocess.STDOUT, encoding="utf-8", timeout=120, start_new_session=True)
        return p.returncode, p.stdout

    def test_install_check_and_update(self):
        self.assertEqual(self.run_installer("check", "path")[0], 2)
        code, out = self.run_installer("yes", "path")
        self.assertEqual(code, 0, out)
        self.assertIn("ESH v1.0.9 installed.", out)
        self.assertNotIn("detached HEAD", out)
        self.assertTrue(os.path.isfile(os.path.join(self.mpv, "scripts", "esh", ".esh-version")))
        self.assertEqual(read(self.conf), read(os.path.join(ROOT, "script-opts", "esh.conf")))
        self.assertEqual(self.run_installer("check", "path")[0], 0)

        # the person's file: a value of their own, one setting missing, no line end at the end
        mine = re.sub(r"(?m)^key_copy=.*\n", "", read(self.conf)).replace("target_lang=\n", "target_lang=de\n").rstrip("\n")
        with open(self.conf, "w", encoding="utf-8") as f:
            f.write(mine)
        with open(os.path.join(self.repo, "scripts", "esh", "new.txt"), "w") as f:
            f.write("x")
        self.commit()
        self.assertEqual(self.run_installer("check", "path")[0], 0)      # (not released yet: no update)
        self.git("tag", "v1.0.10")
        code, out = self.run_installer("check", "path")
        self.assertEqual(code, 10, out)
        self.assertIn("v1.0.9 -> v1.0.10", out)
        code, out = self.run_installer("yes", "path")
        self.assertEqual(code, 0, out)
        self.assertIn("ESH updated: v1.0.9 -> v1.0.10", out)
        self.assertIn("ESH is up to date (v1.0.10).", self.run_installer("check", "path")[1])
        self.assertTrue(os.path.isfile(os.path.join(self.mpv, "scripts", "esh", "new.txt")))
        # the missing setting is back in its place, not at the end; the value of their own stays
        shipped = read(os.path.join(ROOT, "script-opts", "esh.conf"))
        self.assertEqual(read(self.conf), shipped.replace("target_lang=\n", "target_lang=de\n"))
        backups = [f for f in os.listdir(os.path.dirname(self.conf)) if ".bak." in f]
        self.assertEqual(len(backups), 1)
        self.assertEqual([f for f in os.listdir(self.mpv) if f.startswith(".esh-")], [])

    def test_legacy_update_keeps_entire_config(self):
        self.assertEqual(self.run_installer("yes", "path")[0], 0)
        mine = read(self.conf) + "# my custom comment\n"
        with open(self.conf, "w", encoding="utf-8") as f:
            f.write(mine)
        with open(os.path.join(self.repo, "scripts", "esh", "new.txt"), "w") as f:
            f.write("new version")
        self.commit()
        self.git("tag", "v1.0.10")
        code, out = self.run_installer("yes", "path", "legacy_keep")
        self.assertEqual(code, 0, out)
        self.assertEqual(read(self.conf), mine)
        self.assertEqual(read(os.path.join(self.mpv, "scripts", "esh", "new.txt")), "new version")
        self.assertFalse(any(".bak." in name for name in os.listdir(os.path.dirname(self.conf))))

    def test_renamed_obsolete_and_extra_settings(self):
        self.assertEqual(self.run_installer("yes", "path")[0], 0)
        shipped = read(self.conf)
        mine = re.sub(r"(?m)^key_copy=.*$", "old_copy_key=x", shipped).replace("#ui_language=en", "ui_language=de")
        mine += "gone_setting=1\nbrowser_provider_2=bing\n"
        with open(self.conf, "w", encoding="utf-8") as f:
            f.write(mine)
        with open(os.path.join(self.repo, "installer", "renamed-settings.txt"), "w") as f:
            f.write("# a comment\nold_copy_key older_name\nolder_name key_copy\n")
        self.commit()
        self.git("tag", "v1.0.10")
        code, out = self.run_installer("yes", "path")
        self.assertEqual(code, 0, out)
        self.assertIn("old_copy_key -> key_copy", out)
        self.assertIn("gone_setting", out)
        expected = re.sub(r"(?m)^key_copy=.*$", "key_copy=x", shipped).replace("#ui_language=en", "ui_language=de")
        expected = re.sub(r"(?m)^(browser_provider_1=.*\n)", r"\1browser_provider_2=bing\n", expected)
        self.assertEqual(read(self.conf), expected)

    def test_no_answer_is_not_a_yes(self):
        self.assertNotEqual(self.run_installer("path")[0], 0)
        self.assertFalse(os.path.exists(self.mpv))

    def test_confirmation_names_destination_and_post_install_hints(self):
        out = self.answer("n", "path")
        self.assertIn(f"Create {self.mpv} and install ESH there?", out)
        self.assertNotIn("Installing into:", out)
        self.assertFalse(os.path.exists(self.mpv))
        os.makedirs(self.mpv)
        out = self.answer("n", "path")
        self.assertIn(f"Install ESH in {self.mpv}?", out)
        self.assertNotIn("Installing into:", out)
        self.assertEqual(os.listdir(self.mpv), [])
        code, out = self.run_installer("yes", "path")
        self.assertEqual(code, 0, out)
        self.assertIn("Installing into:", out)
        self.assertIn("Alt+m opens the settings again.", out)
        self.assertIn("To update later, use Update in the settings menu or run this installer again.", out)

    def test_questions_before_changes(self):
        out = self.answer("n", "path")
        self.assertIn("Nothing was changed.", out)
        self.assertFalse(os.path.exists(self.mpv))

        self.answer("y\nn", "path")                      # install, but do not write esh.conf
        self.assertTrue(os.path.isfile(os.path.join(self.mpv, "scripts", "esh", "main.lua")))
        self.assertFalse(os.path.exists(self.conf))

        self.assertEqual(self.run_installer("yes", "path", "force")[0], 0)
        mine = os.path.join(self.mpv, "scripts", "esh", "mine.txt")
        for file in (mine, self.conf):
            with open(file, "w") as f:
                f.write(read(os.path.join(ROOT, "script-opts", "esh.conf")) + "# mine\n")
        self.answer("n", "path", "overwrite")            # keep the installed files
        self.assertTrue(os.path.exists(mine))
        self.answer("y\nn\ny", "path", "overwrite")      # replace them, keep the values, save a backup
        self.assertFalse(os.path.exists(mine))
        self.assertNotIn("# mine", read(self.conf))      # (the update itself is not asked about)
        folder = os.path.dirname(self.conf)
        backups = [f for f in os.listdir(folder) if ".bak." in f]
        self.assertEqual(len(backups), 1)
        self.assertIn("# mine", read(os.path.join(folder, backups[0])))
        with open(self.conf, "a") as f:
            f.write("# mine\n")
        self.answer("y\ny", "path", "overwrite")         # back to the defaults
        self.assertNotIn("# mine", read(self.conf))

    def test_language(self):
        title = "ESH installer"
        for lang, code in (("de_DE.UTF-8", "de"), ("pt_PT.UTF-8", "pt-pt"), ("pt_BR.UTF-8", "pt"),
                           ("zh_TW.UTF-8", "zh-tw"), ("zh_CN.UTF-8", "zh"), ("ru_RU.UTF-8", "ru"), ("nb_NO.UTF-8", "nb"), ("no_NO.UTF-8", "nb"), ("hy_AM.UTF-8", "hy"), ("ka_GE.UTF-8", "ka")):
            with self.subTest(lang):
                code_, out = self.run_installer("yes", "path", lang=lang)
                self.assertEqual(code_, 0, out)
                self.assertIn(language(code)[title], out)
        for lang in ("C", "en_GB.UTF-8", "xx_XX.UTF-8"):
            self.assertIn(title, self.run_installer("yes", "path", lang=lang)[1])
        self.assertIn(language("ja")[title], self.run_installer("yes", "path", "ja")[1])


@unittest.skipUnless(shutil.which("bash") and shutil.which("git"), "bash or git not installed")
class BashTests(InstallTests, unittest.TestCase):
    def command(self, *args):
        options = {"check": ["--check"], "yes": ["--yes"], "path": ["--path", self.mpv], "ja": ["--lang", "ja"],
                   "force": ["--force"], "deps": ["--deps"], "overwrite": ["--overwrite-config"], "legacy_keep": ["--no-merge-config"]}
        return ["bash", BASH] + [x for a in args for x in options[a]]

    @unittest.skipUnless(os.uname().sysname == "Linux", "uses a pretend pacman")
    def test_programs_are_installed_only_after_a_yes(self):
        tools = os.path.join(self.dir, "bin")
        log = os.path.join(self.dir, "log")
        os.makedirs(tools)
        for tool in ("bash", "uname", "mktemp", "dirname", "cat", "sed", "head", "rm", "id", "tr", "touch", "chmod"):
            os.symlink(shutil.which(tool), os.path.join(tools, tool))
        for name, text in (("sudo", '"$@"'), ("pacman", 'echo "$@" >> "%s"; cd "%s"; touch ffmpeg ffprobe ffplay; '
                                                         'chmod +x ffmpeg ffprobe ffplay' % (log, tools))):
            with open(os.path.join(tools, name), "w") as f:
                f.write("#!%s\n%s\n" % (shutil.which("bash"), text))
            os.chmod(os.path.join(tools, name), 0o755)
        with unittest.mock.patch.dict(os.environ, PATH=tools):
            self.run_installer("yes", "deps")
            self.answer("n", "deps")
            self.assertFalse(os.path.exists(log))
            out = self.answer("n\ny", "deps")            # (curl: no, ffmpeg: yes)
        self.assertEqual(read(log), "-S ffmpeg\n", out)
        self.assertIn("[+] ffmpeg + ffprobe", out)

    def answer(self, answers, *args):                    # (it only asks on a terminal)
        master, slave = os.openpty()
        os.write(master, (answers + "\nn" * 12 + "\n").encode())     # (n: install no programs)
        try:
            p = subprocess.run(self.command(*args), env=self.environment(), stdin=slave, stdout=subprocess.PIPE,
                               stderr=subprocess.STDOUT, encoding="utf-8", timeout=120, start_new_session=True)
        finally:
            os.close(master)
            os.close(slave)
        return p.stdout

    def test_the_only_folder_is_not_taken_without_asking(self):
        os.makedirs(os.path.join(self.home, ".config", "mpv"))
        self.answer("c\n" + self.mpv + "\ny\ny")
        self.assertTrue(os.path.isfile(self.conf))
        self.assertEqual(os.listdir(os.path.join(self.home, ".config", "mpv")), [])


@unittest.skipUnless(shutil.which("pwsh") and shutil.which("git"), "PowerShell 7 or git not installed")
class PowerShellTests(InstallTests, unittest.TestCase):
    def command(self, *args):
        options = {"check": ["-Check"], "yes": ["-Yes"], "path": ["-Path", self.mpv], "ja": ["-Lang", "ja"],
                   "force": ["-Force"], "overwrite": ["-OverwriteConfig"], "legacy_keep": ["-NoMergeConfig"]}
        return ["pwsh", "-NoProfile", "-File", PWSH] + [x for a in args for x in options[a]]

    def answer(self, answers, *args):
        p = subprocess.run(self.command(*args), env=self.environment(), input=answers + "\nn" * 12 + "\n", stdout=subprocess.PIPE,
                           stderr=subprocess.STDOUT, encoding="utf-8", timeout=120, start_new_session=True)
        return p.stdout

    def test_programs_are_installed_only_after_a_yes(self):
        tools = os.path.join(self.dir, "bin")
        log = os.path.join(self.dir, "log")
        os.makedirs(tools)
        with open(os.path.join(tools, "winget"), "w") as f:
            f.write('#!/bin/sh\necho "$@" >> "%s"\nexit 1\n' % log)
        os.chmod(os.path.join(tools, "winget"), 0o755)
        with unittest.mock.patch.dict(os.environ, PATH=tools + os.pathsep + os.environ["PATH"]):
            self.run_installer("yes", "path")
            self.answer("y", "path", "force")
            self.assertFalse(os.path.exists(log))
            out = self.answer("y\ny", "path", "force")   # (replace ESH: yes, ffmpeg: yes)
        self.assertEqual(read(log), "install Gyan.FFmpeg --source winget\n", out)
        self.assertIn("This command failed: winget install Gyan.FFmpeg", out)

    def test_registered_mpv(self):
        folder = os.path.join(self.dir, "any where")
        os.makedirs(folder)
        exe = os.path.join(folder, "mpv.exe")
        open(exe, "w").close()
        for key, value in (("App Paths", exe), ("shell", '"%s" "%%1"' % exe)):
            with self.subTest(key):               # (a pretend registry; the other key has the bare "mpv.exe" of --register)
                script = ("function Get-ItemProperty($LiteralPath) { [pscustomobject]@{ '(default)' = "
                          "$(if ($LiteralPath -like 'HKCU:*%s*') { '%s' } else { 'mpv.exe -- \"%%L\"' }) } }; & '%s'" % (key, value, PWSH))
                p = subprocess.run(["pwsh", "-NoProfile", "-Command", script], env=self.environment(), input="1\nn\n",
                                   stdout=subprocess.PIPE, stderr=subprocess.STDOUT, encoding="utf-8", timeout=120)
                self.assertIn("new folder next to " + exe, p.stdout)

    def test_portable_mpv(self):
        os.makedirs(os.path.join(self.home, "mpv"))      # (the standard folder: it must not win by itself)
        for name, typed in (("by exe", "mpv.exe"), ("by folder", "")):
            with self.subTest(name):
                folder = os.path.join(self.dir, name)
                os.makedirs(folder)
                open(os.path.join(folder, "mpv.exe"), "w").close()
                missing = os.path.join(self.dir, "nowhere", "mpv.exe")
                out = self.answer("c\n%s\nr\nc\n%s\ny\ny" % (missing, os.path.join(folder, typed)))
                self.assertIn("mpv.exe missing", out)
                self.assertIn("ignores your settings in " + os.path.join(self.home, "mpv"), out)
                self.assertTrue(os.path.isfile(os.path.join(folder, "portable_config", "script-opts", "esh.conf")), out)
        self.assertEqual(os.listdir(os.path.join(self.home, "mpv")), [])


@unittest.skipUnless(shutil.which("lua") and shutil.which("bash"), "lua or bash not installed")
class MenuTests(unittest.TestCase):
    """The Update page of the menu, with a pretend mpv, curl and terminal."""

    LUA = r"""
local root, version = arg[1], arg[2]
local function process(args) return args end
local mp = {command_native_async = function(args, done)
    local quoted = {}
    for i, a in ipairs(args) do quoted[i] = "'" .. a:gsub("'", "'\\''") .. "'" end
    local pipe = io.popen(table.concat(quoted, " ") .. " 2>/dev/null; printf '\nstatus=%s' $?")
    local out = pipe:read("*a"); pipe:close()
    local body, status = out:match("^(.*)\nstatus=(%d+)$")
    done(true, {stdout = body, stderr = "", status = tonumber(status)})
end}
local shared = {mp = mp, options = {ui_language = "en"}, state = {}, read = function() return version end,
    feature = {tr = function(s) return s end, trf = string.format}, sys = {windows = false, process = process},
    trim = function(s) return (s:gsub("^%s+", ""):gsub("%s+$", "")) end, curl_failure = function() return "curl" end}
assert(loadfile(root .. "/scripts/esh/modules/update.lua"))(shared)
local function rows() return shared.feature.update.rows(function() end, function() return true end) end
local function run(id) for _, r in ipairs(rows()) do if r.id == id then r.run(); return end end; error("no row " .. id) end
run("update_check")
for _, r in ipairs(rows()) do print(r.text) end
run("update_programs_install")
for _, r in ipairs(rows()) do if r.id == "update_status" then print(r.text) end end
"""

    def test_startup_and_manual_update_focus(self):
        lua = r"""
local root = arg[1]
local old, new = string.rep("a", 40), string.rep("b", 40)
local function fixture(menu_open)
    local calls, notices, focus = {}, {}, {}
    local shared = {state = {menu_open = menu_open}, options = {ui_language = "en"},
        feature = {tr = function(s) return s end, trf = string.format},
        sys = {windows = false, process = function(args) return args end},
        trim = function(s) return s:match("^%s*(.-)%s*$") end, curl_failure = function() return "failed" end,
        read = function() return "repo=https://github.com/o/r\ncommit=" .. old .. "\nref=release\nversion=v1.3.0\n" end,
        mp = {command_native_async = function(args, done) calls[#calls+1] = {args, done} end,
              osd_message = function(s) notices[#notices+1] = s end}}
    assert(loadfile(root .. "/scripts/esh/modules/update.lua"))(shared)
    local update = shared.feature.update
    local function reopen(id)
        focus[#focus+1] = id
        update.rows(reopen, function() return true end)
    end
    local function answer(commit)
        calls[1][2](true, {status=0, stdout="\n200 https://github.com/o/r/releases/tag/v1.3.1"})
        calls[2][2](true, {status=0, stdout=commit .. "\n200 https://api.github.com/"})
    end
    return update, calls, notices, focus, reopen, answer
end
-- Quiet startup check does not launch the installer or show an error/current-version notice.
local u, calls, notices, focus, reopen, answer = fixture(false)
u.check_at_start(); answer(new)
assert(#calls == 2 and #notices == 1 and notices[1]:find("v1.3.1", 1, true))
u, calls, notices, focus, reopen, answer = fixture(false)
u.check_at_start(); answer(old); assert(#calls == 2 and #notices == 0)
u, calls, notices, focus, reopen, answer = fixture(false)
u.check_at_start(); calls[1][2](false, nil); assert(#calls == 1 and #notices == 0)
-- A page opened during the startup check redraws when its answer arrives.
u, calls, notices, focus, reopen, answer = fixture(true)
u.check_at_start(); u.rows(reopen, function() return true end); answer(new)
assert(#focus == 1 and #notices == 0 and #calls == 2)
local found = false
for _, row in ipairs(u.rows(reopen, function() return true end)) do if row.id == "update_apply" then found = true end end
assert(found)
-- A normal check already owns the redraw; do not jump back after focusing Update ESH.
u, calls, notices, focus, reopen, answer = fixture(true)
for _, row in ipairs(u.rows(reopen, function() return true end)) do
    if row.id == "update_check" then row.run() end
end
answer(new)
assert(#calls == 3)
calls[3][2](true, {status=0, stdout=""})
assert(table.concat(focus, ",") == "update_check,update_apply", table.concat(focus, ","))
"""
        with tempfile.TemporaryDirectory() as folder:
            script = os.path.join(folder, "check.lua")
            with open(script, "w", encoding="utf-8") as f:
                f.write(lua)
            result = subprocess.run([shutil.which("lua"), script, ROOT], capture_output=True, text=True, timeout=30)
            self.assertEqual(result.returncode, 0, result.stderr)

    def test_restart_reopens_media_and_keeps_old_player_on_failure(self):
        lua = r"""
local root = arg[1]
local old, new = string.rep("a", 40), string.rep("b", 40)
local function fixture(path, entries, pos, platform, fails, missing)
    local installed, calls, commands = old, {}, {}
    local executable = platform == "windows" and "C:/My Player/mpv.exe"
        or platform == "macos" and "/Applications/mpv.app/Contents/MacOS/mpv" or "/usr/bin/mpv"
    local config = platform == "windows" and "C:/My Player/portable_config/" or "/tmp/config with spaces/"
    local shared = {state = {}, options = {ui_language = "en"},
        feature = {tr = function(s) return s end, trf = string.format},
        trim = function(s) return s:match("^%s*(.-)%s*$") end, curl_failure = function() return "failed" end,
        utils = {getpid = function() return 123 end, file_info = function() return not missing and {is_file=true} end},
        sys = {windows = platform == "windows", macos = platform == "macos",
            run = function(args) if not missing then return {stdout=executable .. "\n"} end end,
            expand_path = function(p) if p == "~~exe_dir/mpv.exe" then return executable else return config end end,
            process = function(args, extra) local request = extra or {}; request.args = args; request.name = "subprocess"; return request end},
        read = function() return "repo=https://github.com/o/r\ncommit=" .. installed .. "\nref=release\n" end,
        mp = {command_native_async = function(_, done) installed = new; done(true, {status=0, stdout="", stderr=""}) end,
            command_native = function(command)
                if command[1] == "expand-path" then return config end
                calls[#calls+1] = command
                return {status=fails and -1 or 0}
            end,
            get_property = function(k) if k == "path" then return path end end,
            get_property_number = function(k) return pos end,
            get_property_native = function(k)
                if k == "playlist" then return entries elseif k == "pause" or k == "seekable" then return true end
                return false
            end,
            command = function(cmd) commands[#commands+1] = cmd end}}
    assert(loadfile(root .. "/scripts/esh/modules/update.lua"))(shared)
    local update = shared.feature.update
    update.run(function() end)
    local function rows() return update.rows(function() end, function() return true end) end
    assert(shared.restart_pending)
    for _, row in ipairs(rows()) do if row.id == "update_restart" then assert(row.text == "Restart mpv"); row.run() end end
    return calls, commands, rows, executable, config
end
local function has(args, value) for _, arg in ipairs(args) do if arg == value then return true end end return false end
local file = "/tmp/日本語 video with spaces.mkv"
local entries = {{filename="/tmp/previous.mkv"},{filename="different name.mkv"},{filename="--literal next.mkv"}}
for _, platform in ipairs({"linux", "windows", "macos"}) do
    local calls, commands, rows, executable, config = fixture(file, entries, 1, platform)
    assert(#calls == 1 and calls[1].detach and not calls[1].capture_stdout and not calls[1].capture_stderr)
    local args = calls[1].args
    assert(args[1] == executable and has(args, "--config-dir=" .. config) and has(args,"--playlist-start=1"))
    assert(has(args,"--resume-playback=yes") and has(args,"--pause=yes"))
    assert(args[#args-3] == "--" and args[#args-2] == entries[1].filename and args[#args-1] == file and args[#args] == entries[3].filename)
    assert(table.concat(commands, ",") == "write-watch-later-config,quit")
end
local calls, commands = fixture(nil, {}, -1, "linux")
assert(#calls == 1 and has(calls[1].args,"--idle=yes") and has(calls[1].args,"--force-window=yes"))
assert(#commands == 1 and commands[1] == "quit")
local calls, commands, rows = fixture(file, entries, 1, "linux", true)
assert(#calls == 1 and #commands == 1 and commands[1] == "write-watch-later-config")
local error_shown = false
for _, row in ipairs(rows()) do if row.id == "update_status" then error_shown = row.text:find("Could not restart mpv",1,true) ~= nil end end
assert(error_shown)
local calls, commands = fixture("-", {}, 0, "linux")
assert(#calls == 0 and #commands == 0)
local calls, commands = fixture(file, entries, 1, "linux", false, true)
assert(#calls == 0 and #commands == 0)
"""
        with tempfile.TemporaryDirectory() as folder:
            script = os.path.join(folder, "restart.lua")
            with open(script, "w", encoding="utf-8") as f:
                f.write(lua)
            result = subprocess.run([shutil.which("lua"), script, ROOT], capture_output=True, text=True, timeout=30)
            self.assertEqual(result.returncode, 0, result.stderr)

    def test_missing_programs(self):
        with tempfile.TemporaryDirectory() as folder:
            tools = os.path.join(folder, "bin")
            log = os.path.join(folder, "log")
            os.makedirs(tools)
            for tool in ("bash", "sh", "uname", "mktemp", "dirname", "cat", "sed", "head", "rm", "id", "tr", "chmod", "cp", "awk"):
                os.symlink(shutil.which(tool), os.path.join(tools, tool))
            commit = "a" * 40
            for name, text in (
                    ("pacman", "exit 1"),
                    ("curl", 'while [ $# -gt 0 ]; do case "$1" in -o) out="$2" ;; http*) url="$1" ;; esac; shift; done\n'
                             'case "$url" in */%s/installer/install-linux-macos.sh) cp "%s" "$out" ;; '
                             '*) printf "%s\\n200 %%s" "$url" ;; esac' % (commit, BASH, commit)),
                    ("term", '[ "$1" = -e ] && cat "$2" > "%s.new" && cp "%s.new" "%s"' % (log, log, log))):
                with open(os.path.join(tools, name), "w") as f:
                    f.write("#!%s\n%s\n" % (shutil.which("bash"), text))
                os.chmod(os.path.join(tools, name), 0o755)
            lua = os.path.join(folder, "t.lua")
            with open(lua, "w") as f:
                f.write(self.LUA)
            version = "commit=%s\nrepo=https://github.com/o/r\nref=main\n" % commit

            def run(**env):
                return subprocess.run([shutil.which("lua"), lua, ROOT, version], stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                                      encoding="utf-8", timeout=60, start_new_session=True,
                                      env={"PATH": tools, "HOME": folder, "TMPDIR": folder, **env}).stdout
            out = run(TERMINAL="term")
            self.assertIn("Up to date.", out)
            self.assertIn("ffmpeg + ffprobe (missing, optional)\n    install: sudo pacman -S ffmpeg\n", out)
            self.assertIn("Install missing programs", out)
            for _ in range(50):                           # (the terminal is started and left alone)
                if os.path.exists(log):
                    break
                time.sleep(0.1)
            self.assertRegex(read(log), r"install\.sh --deps --repo https://github.com/o/r --ref a{40} --lang en\n")
            self.assertIn("No terminal window could be opened.", run())


if __name__ == "__main__":
    unittest.main()
