-- The "Update" page of the settings menu: tells which version of ESH is installed, asks the repository for a
-- newer release and, on request, runs the installer of the repository (installer/install-*) to replace scripts/esh.
-- It works for an ESH that the installer put there: the installer leaves scripts/esh/.esh-version behind (the
-- commit, the repository and what it follows: "release", or a branch or tag). Loaded by settings.lua the first time the page is opened.
local shared = ...
local mp, options, feature, sys, trim, curl_failure = shared.mp, shared.options, shared.feature, shared.sys, shared.trim, shared.curl_failure
local runtime = shared.state
local tr, trf = feature.tr, feature.trf

local update = {}
feature.update = update

-- (GitHub's hosts: a commit, the installer files, the latest release)
local API_BASE, RAW_BASE, WEB_BASE = "https://api.github.com", "https://raw.githubusercontent.com", "https://github.com"

local state = {
    installed = nil, -- {commit, repo, ref, installed} of scripts/esh/.esh-version
    latest = nil,    -- the newest commit found by the last check
    tag = nil,       -- the release it belongs to (when following releases)
    busy = nil,      -- "check" or "update" while it runs
    message = nil, bad = false,
    programs = nil,  -- what ESH can use and is missing: a list of {name, install}, from the installer
    finished = false, -- updated: scripts/esh holds a newer version than the one running
}

local function read_installed()
    local text = shared.read(".esh-version")
    if not text then return nil end
    local info = {}
    for key, value in text:gmatch("([%w_]+)=([^\r\n]*)") do info[key] = trim(value) end
    if not (info.commit and info.commit:match("^%x+$")) then return nil end
    -- ("HEAD" is what installers wrote before there were releases)
    if (info.ref or "") == "" or info.ref == "HEAD" then info.ref = "release" end
    return info
end

local function short(commit) return (commit or ""):sub(1, 7) end

-- The release tag (the commit for an ESH installed without one). On a branch both: many commits share a version.
local function installed_label(info)
    local version = info.version
    -- (older installers wrote no version: the latest release names it when the commit is the same)
    if (version or "") == "" then
        return info.ref == "release" and state.latest == info.commit and state.tag or short(info.commit)
    end
    if info.ref == "release" then return version end
    return version .. " (" .. short(info.commit) .. ")"
end

local function latest_label(info)
    return info.ref == "release" and state.tag or short(state.latest)
end

local function github_parts(repo)
    local owner, name = (repo or ""):match("^https?://github%.com/([^/]+)/([^/]+)$")
    if not owner then return nil end
    return owner, (name:gsub("%.git$", ""))
end

local function last_line(text)
    local found
    for line in tostring(text or ""):gmatch("[^\r\n]+") do
        if trim(line) ~= "" then found = trim(line) end
    end
    return found and found:sub(1, 160) or nil
end

local function curl_args(url, extra)
    local args = {"curl", "--disable", "--silent", "--show-error", "--location", "--max-redirs", "3",
        "--connect-timeout", "5", "--max-time", "15", "--proto", "=http,https",
        "--header", "User-Agent: " .. (feature.user_agent or "ESH for mpv")}
    for _, arg in ipairs(extra) do args[#args + 1] = arg end
    if options.curl_ssl_no_revoke then table.insert(args, 3, "--ssl-no-revoke") end
    args[#args + 1] = "--url"; args[#args + 1] = url
    return args
end

local function powershell_quote(text) return "'" .. (tostring(text):gsub("'", "''")) .. "'" end

local function installer_url(info, ref)
    local owner, name = github_parts(info.repo)
    return ("%s/%s/%s/%s/installer/%s"):format(RAW_BASE, owner, name, ref,
        sys.windows and "install-windows.ps1" or "install-linux-macos.sh")
end

local function powershell(command)
    return {"powershell", "-NoProfile", "-NonInteractive", "-WindowStyle", "Hidden", "-ExecutionPolicy", "Bypass", "-Command",
        "$ErrorActionPreference='Stop'; "
            .. "[Net.ServicePointManager]::SecurityProtocol = [Net.ServicePointManager]::SecurityProtocol -bor [Net.SecurityProtocolType]::Tls12; "
            .. command}
end

-- Downloads the installer and runs it hidden, with the options of its system.
local function installer_args(url, windows_options, unix_options)
    if sys.windows then
        return powershell("$s = (Invoke-WebRequest -UseBasicParsing -Uri " .. powershell_quote(url) .. ").Content; "
            .. "if ($s -is [byte[]]) { $s = [Text.Encoding]::UTF8.GetString($s) }; $s = $s.TrimStart([char]0xFEFF); $ErrorActionPreference = 'Continue'; "
            .. "& ([scriptblock]::Create($s)) " .. windows_options)
    end
    local script = 'set -e; f="$(mktemp)"; trap \'rm -f "$f"\' EXIT; curl -fsSL "$1" -o "$f"; shift; bash "$f" "$@"'
    local args = {"/bin/bash", "-c", script, "esh-update", url}
    for _, option in ipairs(unix_options) do args[#args + 1] = option end
    return args
end

-- The missing programs in the installer's report: "  [!] NAME (missing, optional)  - NOTE", then "      install: COMMAND".
-- nil when there is no report in the text.
local function missing_programs(output)
    local found, current, reported = {}, nil, false
    for line in output:gmatch("[^\r\n]+") do
        local mark, text = line:match("^  %[([%+!%?])%] (.*)$")
        if mark then
            reported = true
            current = mark == "!" and {name = (text:gsub("  %- .*$", ""))} or nil
            if current then found[#found + 1] = current end
        elseif current and line:match("^      %S") then
            current.install = trim(line)
            current = nil
        end
    end
    return reported and found or nil
end

-- Has the installer of the version in use look for the programs. (With "yes" it only reports.)
local function check_programs(info, done)
    if not github_parts(info.repo) then done(); return end
    local args = installer_args(installer_url(info, info.commit),
        "-Yes -Deps -Repo " .. powershell_quote(info.repo) .. " -Ref " .. info.commit .. " -Lang " .. powershell_quote(options.ui_language),
        {"--yes", "--deps", "--repo", info.repo, "--ref", info.commit, "--lang", options.ui_language})
    mp.command_native_async(sys.process(args), function(_, result)
        -- (it ends with 1 when something required is missing; no answer: keep what is known)
        state.programs = missing_programs(result and result.stdout or "") or state.programs
        done()
    end)
end

-- Opens a terminal window with the installer, which asks for each missing program (a password may be needed).
local TERMINAL_SCRIPT = [[
set -e
url="$1"; shift
d="$(mktemp -d)"; trap 'rm -rf "$d"' EXIT
curl -fsSL "$url" -o "$d/install.sh"
{ echo '#!/bin/bash'
  printf 'bash %q' "$d/install.sh"; printf ' %q' "$@"; echo
  printf 'rm -rf %q\n' "$d"
  echo 'echo; read -r -p "[Enter] "'
} > "$d/run.command"
chmod +x "$d/run.command"
if [ "$(uname -s)" = Darwin ]; then open -a Terminal "$d/run.command"; trap - EXIT; exit 0; fi
for t in "${TERMINAL:-}" xdg-terminal-exec x-terminal-emulator konsole gnome-terminal ptyxis kgx xfce4-terminal kitty foot alacritty wezterm ghostty xterm; do
    [ -n "$t" ] && command -v "$t" >/dev/null 2>&1 || continue
    case "${t##*/}" in
        xdg-terminal-exec) set -- "$t" ;;
        gnome-terminal|ptyxis|kgx) set -- "$t" -- ;;
        xfce4-terminal) set -- "$t" -x ;;
        *) set -- "$t" -e ;;
    esac
    trap - EXIT
    "$@" "$d/run.command" </dev/null >/dev/null 2>&1 &
    exit 0
done
exit 3
]]

local function install_programs(info, done)
    local url = installer_url(info, info.commit)
    local args
    if sys.windows then
        local command = "& (Join-Path $env:TEMP 'esh-installer.ps1') -Deps -Repo " .. powershell_quote(info.repo) .. " -Ref " .. info.commit
            .. " -Lang " .. powershell_quote(options.ui_language) .. "; pause"
        args = powershell("Invoke-WebRequest -UseBasicParsing -Uri " .. powershell_quote(url) .. " -OutFile (Join-Path $env:TEMP 'esh-installer.ps1'); "
            .. "Start-Process powershell -ArgumentList " .. powershell_quote('-NoProfile -ExecutionPolicy Bypass -Command "' .. command .. '"'))
    else
        args = {"/bin/bash", "-c", TERMINAL_SCRIPT, "esh-programs", url, "--deps", "--repo", info.repo, "--ref", info.commit,
            "--lang", options.ui_language}
    end
    mp.command_native_async(sys.process(args), function(success, result)
        state.bad = not (success and result and result.status == 0)
        if not state.bad then state.message = nil
        elseif result and result.status == 3 then state.message = tr("No terminal window could be opened. Run the commands above yourself.")
        else state.message = last_line(result and result.stderr) or tr("The installer failed.") end
        done()
    end)
end

-- Asks the repository for the newest release (or the newest commit of the --ref the installer was given).
-- done() is called once, on the main thread. `quiet` (the check at start): only the version is asked for, the
-- installer is not downloaded to look for programs, and a failure is not reported.
function update.check(done, quiet)
    if state.busy then return end
    local info = read_installed()
    state.installed = info
    state.message, state.bad = nil, false
    if not info or not info.repo or info.repo == "" then done(); return end
    state.busy, state.quiet = "check", quiet
    local released = info.ref == "release"
    local function finish(commit, err)
        if commit then state.latest = commit
        elseif not quiet then state.message, state.bad = err or tr("Could not ask the repository."), true end
        local function complete()
            -- (the Update page was opened while the check at start was still running)
            local redraw = state.redraw
            state.busy, state.quiet, state.redraw = nil, nil, nil
            done()
            if redraw then redraw() end
        end
        if quiet then complete() else check_programs(info, complete) end
    end
    local owner, name = github_parts(info.repo)
    if owner then
        -- curl with the HTTP status on a last line; then(body) on 200
        local function ask(url, extra, next_step)
            extra[#extra + 1] = "--write-out"
            extra[#extra + 1] = sys.windows and "\\n%{http_code} %{url_effective}" or "\n%{http_code} %{url_effective}"
            mp.command_native_async(sys.process(curl_args(url, extra)), function(success, result)
                if not success or not result then finish(nil, tr("Could not ask the repository.")); return end
                if result.status ~= 0 then finish(nil, curl_failure(result)); return end
                local body, status, final = (result.stdout or ""):match("^(.*)\n(%d%d%d) (%S*)%s*$")
                if tonumber(status) == 200 then next_step(trim(body), final); return end
                finish(nil, trf("The repository answered %s.", tostring(status or "?")) ..
                    (tonumber(status) == 404 and (" " .. tr("Is it public?")) or ""))
            end)
        end
        local function ask_commit(ref)
            ask(("%s/repos/%s/%s/commits/%s"):format(API_BASE, owner, name, ref),
                {"--header", "Accept: application/vnd.github.sha"}, function(body)
                    if body:match("^%x+$") and #body >= 7 then finish(body)
                    else finish(nil, tr("Could not ask the repository.")) end
                end)
        end
        if not released then ask_commit(info.ref); return end
        -- (the address redirects to the latest release)
        ask(("%s/%s/%s/releases/latest"):format(WEB_BASE, owner, name), {"--head", "--output", sys.windows and "NUL" or "/dev/null"},
            function(_, final)
                local tag = final:match("/releases/tag/([%w%._%-]+)$")
                if not tag then finish(nil, tr("Could not ask the repository.")); return end
                state.tag = tag
                ask_commit(tag)
            end)
    else
        -- (not on GitHub: ask git)
        local args = released and {"git", "ls-remote", "--tags", "--refs", info.repo} or {"git", "ls-remote", info.repo,
            "refs/heads/" .. info.ref, "refs/tags/" .. info.ref .. "^{}", "refs/tags/" .. info.ref}
        mp.command_native_async(sys.process(args), function(success, result)
            if not success or not result or result.status ~= 0 then
                finish(nil, tr("Could not ask the repository.") .. " " .. (last_line(result and result.stderr) or ""))
                return
            end
            local commit, best = nil, nil
            for sha, ref in (result.stdout or ""):gmatch("(%x+)%s+(%S+)") do
                if released then
                    local version = ref:match("^refs/tags/v([%d%.]+)$")
                    if version then
                        -- (compared number by number: 1.0.10 is after 1.0.9)
                        local key = version:gsub("%d+", function(n) return ("%08d"):format(tonumber(n)) end)
                        if not best or key > best then best, commit, state.tag = key, sha, "v" .. version end
                    end
                elseif not commit or ref:sub(-3) == "^{}" then commit = sha end
            end
            if commit then finish(commit) else finish(nil, tr("Could not ask the repository.")) end
        end)
    end
end

-- The optional check when mpv starts: says so on screen when there is a newer version, and nothing otherwise.
function update.check_at_start()
    update.check(function()
        local info = state.installed
        if state.latest and info and state.latest ~= info.commit and not runtime.menu_open then
            mp.osd_message(trf("ESH %s is available. Update it in the settings menu, under Update.", latest_label(info)), 8)
        end
    end, true)
end

-- Runs the installer of the repository on this config folder, without asking anything. The installer brings
-- esh.conf up to date and saves a backup first.
function update.run(done)
    if state.busy then return end
    local info = read_installed()
    if not github_parts(info and info.repo) then
        state.message, state.bad = tr("Updating from the menu needs a repository on GitHub. Run the installer yourself."), true
        done(); return
    end
    local config_dir = (mp.command_native({"expand-path", "~~/"}) or ""):gsub("[/\\]+$", "")
    if config_dir == "" then state.message, state.bad = tr("The installer failed."), true; done(); return end
    local ref = info.ref ~= "release" and info.ref or nil
    local unix_options = {"--yes", "--path", config_dir, "--repo", info.repo, "--lang", options.ui_language}
    if ref then unix_options[#unix_options + 1] = "--ref"; unix_options[#unix_options + 1] = ref end
    -- (the installer of the version being installed)
    local args = installer_args(installer_url(info, ref or state.tag or "HEAD"),
        "-Yes -Path " .. powershell_quote(config_dir) .. " -Repo " .. powershell_quote(info.repo)
            .. " -Lang " .. powershell_quote(options.ui_language)
            .. (ref and (" -Ref " .. powershell_quote(ref)) or ""),
        unix_options)
    state.busy, state.message, state.bad = "update", nil, false
    mp.command_native_async(sys.process(args), function(success, result)
        state.busy = nil
        local output = (result and result.stdout or "") .. "\n" .. (result and result.stderr or "")
        if success and result and result.status == 0 then
            state.installed = read_installed() or info
            state.programs = missing_programs(output) or state.programs
            if state.installed.commit == info.commit then
                state.message = tr("Up to date.")
            else
                state.finished = true
                shared.restart_pending = true -- (modules not loaded yet are no longer read: they belong to the new version)
                state.message = tr("ESH was updated. Restart mpv for it to take effect.")
            end
        else
            state.bad = true
            state.message = last_line(output) or tr("The installer failed.")
        end
        done()
    end)
end

-- Find this standalone player, including portable Windows and bundled macOS installs. Never run
-- the executable of a libmpv-based frontend as though it were the mpv command-line player.
local function player_executable()
    local utils = shared.utils
    if sys.windows then
        local path = sys.expand_path("~~exe_dir/mpv.exe")
        local info = path and utils.file_info(path)
        return info and info.is_file and path or nil
    end
    local pid = tostring(utils.getpid())
    local result = sys.run(sys.macos and {"ps", "-p", pid, "-o", "comm="}
        or {"readlink", "/proc/" .. pid .. "/exe"})
    local path = result and trim(result.stdout or "") or ""
    if path == "mpv" then return "mpv" end
    if path:sub(1, 1) ~= "/" or path:match("[^/]+$") ~= "mpv" then return nil end
    -- Launch the original AppImage instead of an executable on its temporary mount.
    local image = os.getenv("APPIMAGE")
    if not sys.macos and image and image:lower():match("/mpv[^/]*%.appimage$") then
        local info = utils.file_info(image)
        if info and info.is_file then return image end
    end
    return path
end

local function restart_player()
    local executable = player_executable()
    local config = sys.expand_path("~~/")
    if not executable or not config then return false end
    local args = {executable, "--config-dir=" .. config, "--terminal=no"}
    local path = mp.get_property("path")
    if path and path ~= "" then
        -- stdin and file descriptors cannot be reopened by another process.
        if path == "-" or path:match("^fd://") or path:match("^fdclose://") then return false end
        local playlist = mp.get_property_native("playlist", {})
        local pos = mp.get_property_number("playlist-playing-pos", mp.get_property_number("playlist-pos", -1))
        local files = {}
        if type(playlist) == "table" and playlist[pos + 1] then
            for i, entry in ipairs(playlist) do
                if type(entry.filename) ~= "string" or entry.filename == "" or entry.filename == "-"
                    or entry.filename:match("^fd://") or entry.filename:match("^fdclose://") then
                    files = {}; break
                end
                files[i] = entry.filename
            end
        end
        if #files == 0 then files, pos = {path}, 0 else files[pos + 1] = path end
        args[#args + 1] = "--playlist-start=" .. tostring(pos)
        args[#args + 1] = "--shuffle=no" -- the playlist is already in its current order
        args[#args + 1] = "--pause=" .. (mp.get_property_native("pause") and "yes" or "no")
        args[#args + 1] = "--fullscreen=" .. (mp.get_property_native("fullscreen") and "yes" or "no")
        -- mpv saves position and selected tracks before the replacement process opens the same file.
        if mp.get_property_native("seekable") then
            mp.command("write-watch-later-config")
            args[#args + 1] = "--resume-playback=yes"
        end
        args[#args + 1] = "--" -- file names must never be treated as options, including names with spaces
        for _, name in ipairs(files) do args[#args + 1] = name end
    else
        args[#args + 1] = "--idle=yes"
        args[#args + 1] = "--force-window=yes"
    end
    -- Detach so the new player survives when this one closes. Keep the existing instance alive on failure.
    local result = mp.command_native(sys.process(args, {detach = true, capture_stdout = false, capture_stderr = false}))
    if not result or result.status ~= 0 then return false end
    mp.command("quit")
    return true
end

-- The rows of the page. reopen(id) redraws it; alive() tells
-- whether the page is still the one on screen (an answer that arrives later must not bring the menu back).
function update.rows(reopen, alive)
    local rows = {}
    local function header(id, text) rows[#rows + 1] = {id = id, header = true, text = text} end
    local function refresh(id)
        if alive() then reopen(id)
        elseif state.message and not runtime.menu_open then mp.osd_message(state.message, 8) end
    end
    if not state.finished then state.installed = read_installed() end
    if state.busy == "check" and state.quiet then state.redraw = function() refresh("update_check") end end
    local info = state.installed

    if not info then
        header("update_unknown", tr("ESH was not put here by the installer, so its version is not known."))
        header("update_unknown_how", tr("Run the installer once (Releases page); after that this menu can update ESH."))
        return rows
    end

    local when = (info.installed or ""):match("^(%d%d%d%d%-%d%d%-%d%d)")
    header("update_installed", tr("Installed") .. ": " .. installed_label(info) .. (when and (" (" .. when .. ")") or ""))
    if state.latest then header("update_latest", tr("Newest") .. ": " .. latest_label(info)) end

    local available = state.latest ~= nil and state.latest ~= info.commit and not state.finished
    local status
    if state.busy == "check" then status = tr("Checking for updates…")
    elseif state.busy == "update" then status = tr("Updating… (this takes a moment)")
    elseif state.message then status = state.message
    elseif available then status = tr("An update is available.")
    elseif state.latest then status = tr("Up to date.") end
    local programs = not state.busy and state.programs or {}
    if #programs > 0 then
        header("update_programs", tr("Missing programs") .. ":")
        for i, program in ipairs(programs) do
            header("update_program_" .. i, program.name)
            if program.install then header("update_program_install_" .. i, "    " .. program.install) end
        end
    end
    if status then header("update_status", (state.bad and "! " or "") .. status) end

    if not state.busy and not state.finished then
        rows[#rows + 1] = {id = "update_check", text = tr("Check for updates"), run = function()
            update.check(function() refresh(state.latest and state.latest ~= (read_installed() or {}).commit and "update_apply" or "update_check") end)
            reopen("update_check")
        end}
        if available then
            rows[#rows + 1] = {id = "update_apply", text = tr("Update ESH"),
                run = function() update.run(function() refresh("update_restart") end); reopen("update_status") end}
        end
    end
    if #programs > 0 then
        rows[#rows + 1] = {id = "update_programs_install", text = tr("Install missing programs"),
            detail = tr("opens a terminal window that asks for each one"),
            run = function() install_programs(info, function() refresh("update_programs_install") end) end}
    end
    if info.repo and info.repo ~= "" then
        rows[#rows + 1] = {id = "update_changelog", text = tr("Open changelog"), run = function()
            local url = info.repo:gsub("/+$", "")
            if github_parts(info.repo) then url = url .. (info.ref == "release" and "/releases" or ("/commits/" .. info.ref)) end
            shared.open_browser(url)
        end}
    end
    if state.finished then
        rows[#rows + 1] = {id = "update_restart", text = tr("Restart mpv"), run = function()
            if not restart_player() then
                state.message, state.bad = tr("Could not restart mpv. Restart it manually."), true
                reopen("update_restart")
            end
        end}
    end
    return rows
end
