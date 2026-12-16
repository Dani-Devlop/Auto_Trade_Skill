# v21 checkpoint: wineA2 functional test (verbatim session capture, 2026-12-15T23:0xZ)
# Source of truth also on container /root/src/.checkpoints/wineA2_functional.md (fs intact as of 2026-12-16T00:0xZ)

== A2 functional test (fresh prefix, no host changes) ==
lib exists:
total 668
drwxr-xr-x    3 root     root          4096 Nov 30 08:04 .
drwxr-xr-x    9 root     root          4096 Dec 15 23:02 ..
--- wine --version:
wine-11.21
--- wine cmd /c ver:
wine: created the configuration directory '/root/.wine11-test'
002c:fixme:actctx:parse_depend_manifests Could not find dependent assembly L"Microsoft.Windows.Common-Controls" (6.0.0.0)
0054:fixme:actctx:parse_depend_manifests Could not find dependent assembly L"Microsoft.Windows.Common-Controls" (6.0.0.0)
0054:err:vulkan:vulkan_init_once Failed to load libvulkan.so.1
0054:err:wgl:egl_init Failed to load libEGL.so.1: Error relocating /opt/wine-edge/usr/lib/libgallium-26.3.2.so: qsort_r: symbol not found
0054:err:wgl:X11DRV_OpenGLInit Failed to load libGL: Error relocating /opt/wine-edge/usr/lib/libgallium-26.3.2.so: qsort_r: symbol not found
0054:err:wgl:X11DRV_OpenGLInit OpenGL support is disabled.
0054:err:ole:start_rpcss Failed to open RpcSs service
cmd_ver_exit=1
--- reg query test:

HKEY_LOCAL_MACHINE\Software\Microsoft\Windows NT\CurrentVersion
    ProductName    REG_SZ    Windows 10 Pro

reg_exit=0
--- prefix created:
dosdevices
drive_c
system.reg
user.reg
userdef.reg
774	/opt/wine-edge
/proc/self/fd/25         24.6G      2.5G     22.1G  10% /
Mem:           1235         147         326          12         760         941

# NOTES: cmd /c ver exit 1 (comctl32 SxS manifest + RpcSs), registry works; OpenGL
# disabled under host musl (qsort_r) — disclosed in BRIDGE_NOTES_v21_ADDENDUM.md §1.
