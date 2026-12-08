"""Synthetic vendor-reconciliation regression tests (no network)."""
import unittest
from risk_review import reconcile, at_least, source_version
CVE = "CVE-2026-12345"

def scan(name="libdemo", source="demo", files=None, family="debian"):
    p = {"ID":"p","Name":name,"SrcName":source,"SrcEpoch":1,
         "SrcVersion":"2.0","SrcRelease":"2","InstalledFiles":files or []}
    v = {"VulnerabilityID":CVE,"PkgName":name,"PkgID":"p","InstalledVersion":"1:2.0-2",
         "Severity":"HIGH","Status":"affected"}
    return {"Metadata":{"OS":{"Family":family,"Name":"13.8"}},
            "Results":[{"Type":"debian","Packages":[p],"Vulnerabilities":[v]}]}

def vendor(status, fixed=None, source="demo"):
    return {source:{CVE:{"releases":{"trixie":{"status":status,"fixed_version":fixed}}}}}

class RiskReviewTests(unittest.TestCase):
    def test_states_never_clear(self):
        for data, expected in (
            (vendor("open"),"open"),
            (vendor("resolved","1:2.0-1"),"vendor-fixed-version-present-review-required"),
            (vendor("resolved","1:2.0-3"),"installed-source-older-than-fix"),
            (vendor("resolved","0"),"vendor-not-affected-candidate-review-required"),
            ({},"not-assessed")):
            row = reconcile(scan(),data)[0]
            self.assertEqual(row["vendor_state"],expected)
            self.assertEqual(row["review_status"],"open")

    def test_headers(self):
        data = vendor("open",source="linux")
        row = reconcile(scan("linux-libc-dev","linux",["/usr/include/linux/a.h"]),data)[0]
        self.assertEqual(row["exposure_category"],"headers-only-inventory-host-kernel-review-required")
        row = reconcile(scan("linux-libc-dev","linux",["/boot/vmlinuz"]),data)[0]
        self.assertEqual(row["exposure_category"],"runtime-applicability-unreviewed")

    def test_other_vendor(self):
        self.assertEqual(reconcile(scan(family="ubuntu"),vendor("resolved","0"))[0]["vendor_state"],"not-assessed")

    def test_ambiguous_and_empty(self):
        s = scan()
        s["Results"][0]["Packages"] *= 2
        self.assertEqual(reconcile(s,vendor("resolved","0"))[0]["vendor_state"],"not-assessed")
        with self.assertRaises(ValueError):
            reconcile({"Results":[]},{})

    def test_debian_versions(self):
        self.assertEqual(source_version({"SrcVersion":"2.0","SrcEpoch":1,"SrcRelease":"2"}),"1:2.0-2")
        self.assertTrue(at_least("1:2.0-1","2.9-9"))
        self.assertFalse(at_least("2.0~rc1-1","2.0-1"))

if __name__ == "__main__":
    unittest.main()
