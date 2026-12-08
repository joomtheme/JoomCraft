"""Evidence-only reconciliation of high/critical Trivy findings with Debian.
Never waive an advisory or approve release. Use trusted local scan reports.
"""
import argparse
import collections
import datetime
import hashlib
import json
from pathlib import Path
import re
import subprocess

URL = "https://security-tracker.debian.org/tracker/data/json"
VERSION = re.compile(r"[0-9][A-Za-z0-9.+:~\-]{0,200}")

def source_version(p):
    v, e, r = p.get("SrcVersion"), p.get("SrcEpoch", 0), p.get("SrcRelease", "")
    if not isinstance(v, str) or not v or not isinstance(e, int) or e < 0 or not isinstance(r, str):
        raise ValueError("Missing source package version")
    value = (str(e)+":" if e else "") + v + ("-"+r if r else "")
    if not VERSION.fullmatch(value):
        raise ValueError("Invalid Debian source version")
    return value

def at_least(installed, fixed):
    if not VERSION.fullmatch(installed) or not VERSION.fullmatch(fixed):
        raise ValueError("Invalid Debian version")
    p = subprocess.run(["dpkg", "--compare-versions", installed, "ge", fixed],
                       capture_output=True, timeout=10)
    if p.returncode not in (0,1) or p.stderr:
        raise ValueError("Version comparison failed")
    return p.returncode == 0

def reconcile(scan, tracker):
    if not isinstance(scan.get("Results"), list) or not scan["Results"]:
        raise ValueError("Missing scan results")
    os_info = scan["Metadata"]["OS"]
    records = []
    for result in scan["Results"]:
        packages = {}
        for p in result.get("Packages") or []:
            key = p.get("ID")
            packages[key] = None if key in packages else p
        for v in result.get("Vulnerabilities") or []:
            if v["Severity"] not in ("HIGH", "CRITICAL"):
                continue
            row = {"cve":v["VulnerabilityID"], "severity":v["Severity"],
                   "binary_package":v["PkgName"],"installed_binary_version":v["InstalledVersion"],
                   "scanner_status":v.get("Status"),"scanner_fixed_version":v.get("FixedVersion"),
                   "vendor_state":"not-assessed","review_status":"open"}
            records.append(row)
            if (result.get("Type") != "debian" or os_info.get("Family") != "debian"
                    or not str(os_info.get("Name","")).startswith("13.")):
                row["reason"] = "non-trixie; corresponding vendor required"
                continue
            p = packages.get(v.get("PkgID"))
            if not p or p.get("Name") != v["PkgName"] or not p.get("SrcName"):
                row["reason"] = "missing or ambiguous source inventory"
                continue
            src = p["SrcName"]
            row["source_package"] = src
            row["installed_source_version"] = source_version(p)
            files = p.get("InstalledFiles")
            header = (src == "linux" and p["Name"] == "linux-libc-dev"
                      and isinstance(files,list) and bool(files)
                      and all(isinstance(f,str) and f.startswith(
                          ("/usr/include/","/usr/lib/linux/uapi/","/usr/share/doc/")) for f in files))
            row["exposure_category"] = ("headers-only-inventory-host-kernel-review-required"
                                        if header else "runtime-applicability-unreviewed")
            if header:
                row["header_inventory_file_count"] = len(files)
            cve = row["cve"]
            if not re.fullmatch(r"CVE-[0-9]{4}-[0-9]{4,}",cve):
                continue
            vendor = tracker.get(src,{}).get(cve,{}).get("releases",{}).get("trixie")
            if not isinstance(vendor,dict):
                row["reason"] = "missing vendor entry"
                continue
            row["vendor_reference"] = "https://security-tracker.debian.org/tracker/"+cve
            row["vendor"] = {k:vendor[k] for k in ("status","fixed_version","urgency",
                             "nodsa","nodsa_reason","repositories","next_point_update") if k in vendor}
            state, fixed = vendor.get("status"), vendor.get("fixed_version")
            if state == "open":
                row["vendor_state"] = "open"
            elif state == "resolved" and fixed == "0":
                row["vendor_state"] = "vendor-not-affected-candidate-review-required"
            elif state == "resolved" and isinstance(fixed,str) and VERSION.fullmatch(fixed):
                row["vendor_state"] = ("vendor-fixed-version-present-review-required"
                    if at_least(row["installed_source_version"],fixed) else "installed-source-older-than-fix")
            else:
                row["vendor_state"] = "undetermined"
    return records

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--reports",type=Path,required=True)
    parser.add_argument("--tracker",type=Path,required=True)
    parser.add_argument("--out",type=Path,required=True)
    a = parser.parse_args()
    raw = a.tracker.read_bytes()
    tracker = json.loads(raw)
    if not isinstance(tracker,dict) or not tracker:
        raise ValueError("Missing vendor data")
    report = {"schema_version":1,"status":"review-required","tracker_url":URL,
              "tracker_sha256":hashlib.sha256(raw).hexdigest(),
              "reviewed_at_utc":datetime.datetime.now(datetime.timezone.utc).isoformat(),"targets":{}}
    for target in ("joomla5","joomla6","mariadb"):
        data = (a.reports/f"{target}-after.json").read_bytes()
        scan = json.loads(data)
        records = reconcile(scan,tracker)
        report["targets"][target] = {"scan_sha256":hashlib.sha256(data).hexdigest(),
            "image_id":scan["Metadata"]["ImageID"], "records":records,
            "counts_by_vendor_state":dict(collections.Counter(r["vendor_state"] for r in records)),
            "unique_cves":len({r["cve"] for r in records}),"high_critical_records":len(records),
            "header_records":sum(r.get("exposure_category") ==
                "headers-only-inventory-host-kernel-review-required" for r in records)}
    with a.out.open("x",encoding="utf-8") as f:
        json.dump(report,f,indent=2,sort_keys=True)
        f.write("\n")
    print(json.dumps({t:{k:v for k,v in r.items() if k!="records"}
                      for t,r in report["targets"].items()},indent=2))

if __name__ == "__main__":
    main()
