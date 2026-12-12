# hold_awake.ps1 - keep a Windows laptop out of idle Modern Standby while a long job runs, without changing any
# power setting: a per-process power request (SetThreadExecutionState) that Windows drops when this script exits.
# Usage: powershell -ExecutionPolicy Bypass -File hold_awake.ps1 -WaitPid <pid> [-Then "<command>"]
#   waits for process <pid> (for example Blender, or the shell that runs a render queue) to exit, then optionally
#   runs <command> under the same hold. Start it in the background together with EVERY job longer than a few
#   minutes. The Windows pid of a Git Bash job is in /proc/<pid>/winpid. A closed lid still sleeps.
# Why: on a laptop that only has S0 Modern Standby, background jobs stop while it idles; our renders froze for
#   6-10 hours three times before this was started with every job (references/troubleshoot.md, Build and render).
param([int]$WaitPid, [string]$Then = '')
Add-Type -Namespace W -Name P -MemberDefinition '[DllImport("kernel32.dll")] public static extern uint SetThreadExecutionState(uint f);'
[W.P]::SetThreadExecutionState([uint32]2147483649) | Out-Null   # ES_CONTINUOUS | ES_SYSTEM_REQUIRED
"hold set $(Get-Date -Format HH:mm:ss), waiting for pid $WaitPid"
try { Wait-Process -Id $WaitPid -ErrorAction Stop } catch { 'process already gone' }
"process ended $(Get-Date -Format HH:mm:ss)"
if ($Then) { Invoke-Expression $Then; "command ended $(Get-Date -Format HH:mm:ss)" }
[W.P]::SetThreadExecutionState([uint32]2147483648) | Out-Null   # release
