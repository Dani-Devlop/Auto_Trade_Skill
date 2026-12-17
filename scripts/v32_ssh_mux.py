#!/usr/bin/env python3
"""v32 R19-compliant device channel: ONE persistent paramiko Transport, multiplexed channels.

Daemon mode:
  v32_ssh_mux.py start           -> open transport once, serve /tmp/v32_mux.sock (0600)
  v32_ssh_mux.py stop            -> kill daemon by exact PID file (R19: no pkill -f)
Client mode (each request opens a NEW CHANNEL on the SAME transport = multiplexed):
  v32_ssh_mux.py run "<cmd>" [timeout]
  v32_ssh_mux.py put <local> <remote>
  v32_ssh_mux.py get <remote> <local>
  v32_ssh_mux.py status
Secrets: /home/z/my-project/.sshpw (600). Never printed. Auto-reconnect once if transport died.
"""
import os, sys, json, socket, threading, time, stat

PW_FILE = "/home/z/my-project/.sshpw"
HOST = "tramway.proxy.rlwy.net"
PORT = 53142
USER = "root"
SOCK = "/tmp/v32_mux.sock"
PIDF = "/tmp/v32_mux.pid"
STATE = "/tmp/v32_mux_state.json"

def _pw():
    with open(PW_FILE) as f:
        return f.read().strip()

def _connect():
    import paramiko
    t = paramiko.Transport((HOST, PORT))
    t.banner_timeout = 30
    t.start_client(timeout=30)
    t.auth_password(USER, _pw())
    if not t.is_authenticated():
        raise RuntimeError("auth failed")
    return t

# ---------- daemon ----------
def daemon():
    import paramiko
    transport = _connect()

    def save_state(banner):
        try:
            with open(STATE, "w") as f:
                json.dump({"host": HOST, "port": PORT, "connected_at": time.time(),
                           "banner": banner, "active": transport.is_active()}, f)
        except Exception:
            pass

    save_state(transport.get_banner().decode(errors="replace") if transport.get_banner() else "")

    srv = socket.socket(socket.AF_UNIX, socket.SOCK_STREAM)
    try:
        os.unlink(SOCK)
    except FileNotFoundError:
        pass
    srv.bind(SOCK)
    os.chmod(SOCK, 0o600)
    srv.listen(8)

    def handle(conn):
        try:
            req = json.loads(conn.recv(65536).decode())
            kind = req.get("kind")
            resp = {}
            if kind == "run":
                # auto-reconnect once on dead transport
                global_ok = transport.is_active()
                if not global_ok:
                    try:
                        transport.start_client(timeout=30)
                        transport.auth_password(USER, _pw())
                        save_state(transport.get_banner().decode(errors="replace") if transport.get_banner() else "")
                    except Exception as e:
                        resp = {"rc": -99, "out": "", "err": f"transport reconnect failed: {type(e).__name__}"}
                        conn.sendall(json.dumps(resp).encode())
                        conn.close()
                        return
                chan = transport.open_session(timeout=30)
                chan.settimeout(float(req.get("timeout", 120)))
                chan.exec_command(req["cmd"])
                out, err = b"", b""
                while True:
                    if chan.recv_ready():
                        out += chan.recv(65536)
                    if chan.recv_stderr_ready():
                        err += chan.recv_stderr(65536)
                    if chan.exit_status_ready() and not chan.recv_ready() and not chan.recv_stderr_ready():
                        break
                    time.sleep(0.05)
                while chan.recv_ready():
                    out += chan.recv(65536)
                while chan.recv_stderr_ready():
                    err += chan.recv_stderr(65536)
                rc = chan.recv_exit_status()
                chan.close()
                resp = {"rc": rc, "out": out.decode("utf-8", "replace"), "err": err.decode("utf-8", "replace")}
            elif kind == "sftp":
                sftp = paramiko.SFTPClient.from_transport(transport)
                if req["op"] == "put":
                    sftp.put(req["local"], req["remote"])
                else:
                    sftp.get(req["remote"], req["local"])
                sftp.close()
                resp = {"rc": 0, "out": f"{req['op']} ok", "err": ""}
            elif kind == "status":
                resp = {"rc": 0, "out": json.dumps({"active": transport.is_active()}), "err": ""}
            else:
                resp = {"rc": -1, "out": "", "err": "bad kind"}
            conn.sendall(json.dumps(resp).encode())
        except Exception as e:
            try:
                conn.sendall(json.dumps({"rc": -98, "out": "", "err": f"{type(e).__name__}: {e}"}).encode())
            except Exception:
                pass
        finally:
            try:
                conn.close()
            except Exception:
                pass

    with open(PIDF, "w") as f:
        f.write(str(os.getpid()))
    while True:
        conn, _ = srv.accept()
        threading.Thread(target=handle, args=(conn,), daemon=True).start()

# ---------- client ----------
def _req(payload, timeout=180):
    deadline = time.time() + timeout
    last = None
    while time.time() < deadline:
        try:
            c = socket.socket(socket.AF_UNIX, socket.SOCK_STREAM)
            c.settimeout(timeout)
            c.connect(SOCK)
            c.sendall(json.dumps(payload).encode())
            buf = b""
            while True:
                d = c.recv(65536)
                if not d:
                    break
                buf += d
            c.close()
            return json.loads(buf.decode())
        except (FileNotFoundError, ConnectionRefusedError) as e:
            last = e
            time.sleep(1)
    raise last or RuntimeError("mux client timeout")

def main():
    mode = sys.argv[1] if len(sys.argv) > 1 else "status"
    if mode == "start":
        if os.path.exists(PIDF):
            try:
                pid = int(open(PIDF).read().strip())
                os.kill(pid, 0)
                print(f"mux already running pid={pid}")
                return
            except (ProcessLookupError, ValueError):
                pass
        if os.fork():
            # parent waits briefly for socket
            for _ in range(40):
                if os.path.exists(SOCK):
                    break
                time.sleep(0.25)
            print("mux started")
            return
        os.setsid()
        daemon()
    elif mode == "stop":
        if os.path.exists(PIDF):
            pid = int(open(PIDF).read().strip())
            os.kill(pid, 15)
            print(f"mux stopped pid={pid} (exact PID from {PIDF})")
        else:
            print("no mux pid file")
    elif mode == "status":
        print(_req({"kind": "status"}, 20)["out"])
    elif mode == "run":
        cmd = sys.argv[2]
        timeout = int(sys.argv[3]) if len(sys.argv) > 3 else 120
        r = _req({"kind": "run", "cmd": cmd, "timeout": timeout}, timeout + 60)
        if r["out"]:
            print(r["out"], end="" if r["out"].endswith("\n") else "\n")
        if r["err"].strip():
            print("--- STDERR ---")
            print(r["err"], end="" if r["err"].endswith("\n") else "\n")
        print(f"[rc={r['rc']}]")
        sys.exit(r["rc"])
    elif mode == "put":
        r = _req({"kind": "sftp", "op": "put", "local": sys.argv[2], "remote": sys.argv[3]}, 600)
        print(r["out"], r["err"])
    elif mode == "get":
        r = _req({"kind": "sftp", "op": "get", "remote": sys.argv[2], "local": sys.argv[3]}, 600)
        print(r["out"], r["err"])
    else:
        print("unknown mode", mode)
        sys.exit(2)

if __name__ == "__main__":
    main()
