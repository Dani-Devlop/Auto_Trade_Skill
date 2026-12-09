#!/usr/bin/env python3
"""B7: fetch ICT mentorship transcripts (text only, no audio) for playlists:
2016 M01-M04, 2017 M05-M12, 2022. Saves per-video .txt + per-playlist manifest.json.
Failures are logged per video (never fabricated; missing = missing)."""
import json, os, sys, time, datetime, re

OUT = "/home/z/my-project/Auto_Trade_Skill/inbox/raw/batch7/ict_transcripts"
PLAYLISTS = {
    "2016_month01": "PLVgHx4Z63paYzh3KwUFX0UHQUf31CAEXk",
    "2016_month02": "PLVgHx4Z63paZvjqerfbn320myZ06L1MOB",
    "2016_month03": "PLVgHx4Z63paaY69GotBJyZ7KN_U09ra2o",
    "2016_month04": "PLVgHx4Z63pabb9rl1nyG58TG8PG8yzuao",
    "2017_month05": "PLVgHx4Z63paYBN404Q2QZ7D4mOJz1IHAk",
    "2017_month06": "PLVgHx4Z63paaG-26YEf2svQ_EsdGXjws1",
    "2017_month07": "PLVgHx4Z63paYWV_3PDkYajv_oNznvK2aR",
    "2017_month08": "PLVgHx4Z63paZrCT5EaUhJ6sCVNaegCf_c",
    "2017_month09": "PLVgHx4Z63paZfDRSk94aEMoYKUBqQgj0b",
    "2017_month10": "PLVgHx4Z63paZdnxymLp2Ihj-Pc_-foVVV",
    "2017_month11": "PLVgHx4Z63paa4FfJ8zI_QpdJICSLkXTQO",
    "2017_month12": "PLVgHx4Z63paaQ-8s2wrhfi6N2O_lTPuAI",
    "2022":          "PLdRG0akdZ5l_5KrsOmGFU_p7mN5xSKwFT",
}
FILTER = sys.argv[1] if len(sys.argv) > 1 else None  # e.g. "2022"

def list_playlist(pid):
    import yt_dlp
    opts = {"quiet": True, "extract_flat": True, "skip_download": True}
    with yt_dlp.YoutubeDL(opts) as ydl:
        info = ydl.extract_info(f"https://www.youtube.com/playlist?list={pid}", download=False)
    out = []
    for e in info.get("entries") or []:
        if not e:
            continue
        out.append({"id": e.get("id"), "title": e.get("title"),
                    "duration": e.get("duration")})
    return out

def get_transcript(vid):
    # youtube-transcript-api: support both v1.x (fetch) and legacy (get_transcript)
    from youtube_transcript_api import YouTubeTranscriptApi
    try:
        api = YouTubeTranscriptApi()
        try:
            t = api.fetch(vid, languages=["en", "en-US"])
            return " ".join(s.text for s in t), t.language_code if hasattr(t, "language_code") else "en"
        except TypeError:
            t = api.get_transcript(vid, languages=["en", "en-US"])
            return " ".join(s["text"] for s in t), "en"
    except AttributeError:  # legacy module-level API
        t = YouTubeTranscriptApi.get_transcript(vid, languages=["en", "en-US"])
        return " ".join(s["text"] for s in t), "en"

def main():
    os.makedirs(OUT, exist_ok=True)
    for name, pid in PLAYLISTS.items():
        if FILTER and FILTER not in name:
            continue
        pdir = os.path.join(OUT, name)
        os.makedirs(pdir, exist_ok=True)
        mpath = os.path.join(pdir, "manifest.json")
        try:
            vids = list_playlist(pid)
        except Exception as ex:
            json.dump({"playlist": pid, "error": f"enumerate_failed: {type(ex).__name__}: {str(ex)[:200]}",
                       "ts": datetime.datetime.now(datetime.timezone.utc).isoformat()},
                      open(mpath, "w"), indent=1)
            print(f"[{name}] ENUMERATE FAILED: {type(ex).__name__} {str(ex)[:120]}")
            continue
        entries = []
        ok = 0
        for v in vids:
            vid, title = v["id"], v.get("title") or ""
            rec = {"video_id": vid, "title": title, "duration_s": v.get("duration"), "status": "", "language": "", "bytes": 0, "url": f"https://www.youtube.com/watch?v={vid}"}
            fpath = os.path.join(pdir, f"{vid}.txt")
            if os.path.exists(fpath) and os.path.getsize(fpath) > 0:
                rec["status"], rec["bytes"] = "cached", os.path.getsize(fpath)
                entries.append(rec); ok += 1
                continue
            got = False
            for attempt in (1, 2):
                try:
                    text, lang = get_transcript(vid)
                    with open(fpath, "w") as f:
                        f.write(f"# {title}\n# video_id={vid} url={rec['url']} language={lang}\n\n{text}\n")
                    rec.update(status="ok", language=lang, bytes=os.path.getsize(fpath))
                    got = True; ok += 1
                    break
                except Exception as ex:
                    rec["status"] = f"error_attempt{attempt}: {type(ex).__name__}: {str(ex)[:160]}"
                    if attempt == 1:
                        time.sleep(3)
            if not got:
                rec["status"] = "MISSING: " + rec["status"]
            entries.append(rec)
            time.sleep(0.4)
        man = {"playlist_id": pid, "name": name,
               "ts": datetime.datetime.now(datetime.timezone.utc).isoformat(),
               "videos_total": len(vids), "transcripts_ok": ok,
               "videos": entries}
        json.dump(man, open(mpath, "w"), indent=1)
        print(f"[{name}] {ok}/{len(vids)} transcripts fetched")

if __name__ == "__main__":
    main()
