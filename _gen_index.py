# -*- coding: utf-8 -*-
"""生成 APT 仓库索引 (Packages / Packages.gz / Packages.bz2 / Release), 适用于 Cydia/Sileo/Zebra
纯 Python 解析 .deb (ar 归档 + control.tar.gz), 不依赖 ar/tar 命令。"""
import os, hashlib, bz2, gzip, io, tarfile

REPO = os.path.dirname(os.path.abspath(__file__))
DEBS = os.path.join(REPO, "debs")


def ar_members(data):
    """解析 ar 归档, 返回 [(name, bytes)]"""
    assert data[:8] == b"!<arch>\n"
    off = 8
    out = []
    while off + 60 <= len(data):
        hdr = data[off:off + 60]
        name = hdr[0:16].decode("latin1").strip()
        size = int(hdr[48:58].strip() or 0)
        off += 60
        body = data[off:off + size]
        off += size
        if off % 2 == 1:
            off += 1
        if name == "debian-binary":
            continue
        out.append((name, body))
    return out


def read_control(deb_path):
    data = open(deb_path, "rb").read()
    for name, body in ar_members(data):
        if name.startswith("control.tar"):
            if name.endswith(".gz") or name.endswith(".xz") or name.endswith(".zst"):
                try:
                    tf = tarfile.open(fileobj=io.BytesIO(body), mode="r:*")
                except Exception:
                    return None
            else:
                tf = tarfile.open(fileobj=io.BytesIO(body))
            for m in tf.getmembers():
                if m.name in ("control", "./control"):
                    return tf.extractfile(m).read().decode("utf-8", errors="replace")
    return None


def main():
    entries = []
    for fn in sorted(os.listdir(DEBS)):
        if not fn.endswith(".deb"):
            continue
        p = os.path.join(DEBS, fn)
        ctl = read_control(p)
        if not ctl:
            print("skip no control:", fn); continue
        data = open(p, "rb").read()
        ctl = ctl.strip()
        fields = {}
        for line in ctl.splitlines():
            if ":" in line and not line.startswith(" "):
                k, v = line.split(":", 1)
                fields[k.strip()] = v.strip()
        fields["Filename"] = "debs/" + fn
        fields["Size"] = str(len(data))
        fields["MD5sum"] = hashlib.md5(data).hexdigest()
        fields["SHA256"] = hashlib.sha256(data).hexdigest()
        order = ["Package", "Name", "Version", "Architecture", "Description",
                 "Maintainer", "Author", "Section", "Depends", "Installed-Size",
                 "Filename", "Size", "MD5sum", "SHA256"]
        lines = []
        for k in order:
            if k in fields:
                lines.append("%s: %s" % (k, fields[k]))
        for k, v in fields.items():
            if k not in order:
                lines.append("%s: %s" % (k, v))
        entries.append("\n".join(lines))
        print("indexed", fn)

    pkgs = ("\n\n".join(entries) + "\n") if entries else ""
    with open(os.path.join(REPO, "Packages"), "wb") as f:
        f.write(pkgs.encode("utf-8"))
    with open(os.path.join(REPO, "Packages.gz"), "wb") as f:
        f.write(gzip.compress(pkgs.encode("utf-8")))
    with open(os.path.join(REPO, "Packages.bz2"), "wb") as f:
        f.write(bz2.compress(pkgs.encode("utf-8")))

    def h(path):
        return hashlib.sha256(open(path, "rb").read()).hexdigest()
    def sz(path):
        return os.path.getsize(path)

    rel = ["Origin: AKM771 Jailbreak Repo",
           "Label: AKM771 Repo",
           "Suite: stable",
           "Version: 1.0",
           "Codename: ios",
           "Architectures: iphoneos-arm",
           "Components: main",
           "Description: iOS jailbreak apps for iOS 12-14",
           ""]
    for f in ["Packages", "Packages.gz", "Packages.bz2"]:
        p = os.path.join(REPO, f)
        if os.path.exists(p):
            rel.append("%s: %s %d %s" % (f, h(p), sz(p), f))
    rel.append("")
    with open(os.path.join(REPO, "Release"), "w", encoding="utf-8") as f:
        f.write("\n".join(rel) + "\n")
    print("wrote Packages / Packages.gz / Packages.bz2 / Release")


if __name__ == "__main__":
    main()
