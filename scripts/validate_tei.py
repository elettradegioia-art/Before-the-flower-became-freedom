#!/usr/bin/env python3
"""
Lightweight TEI P5 validation check for the Before the Flower Became Freedom repo.
Checks:
  1. XML well-formedness
  2. Unique xml:id values per file
  3. Internal #pointer resolution (ana, who, facs, corresp, ref)
  4. Consistency between TEI/@xml:id suffix and div[@type="poem"]/@n
"""
import glob
import os
import sys
import xml.etree.ElementTree as ET

XML_NS = "{http://www.w3.org/XML/1998/namespace}"
TEI_NS = "{http://www.tei-c.org/ns/1.0}"

def check_file(path):
    errors = []
    try:
        tree = ET.parse(path)
    except ET.ParseError as e:
        return [f"XML ParseError: {e}"]

    root = tree.getroot()
    ids = set()
    for elem in root.iter():
        xid = elem.attrib.get(f"{XML_NS}id")
        if xid:
            if xid in ids:
                errors.append(f"Duplicate xml:id: {xid}")
            ids.add(xid)

    # Check internal pointers
    pointer_attrs = ("ana", "who", "facs", "corresp", "ref")
    for elem in root.iter():
        for attr in pointer_attrs:
            val = elem.attrib.get(attr)
            if not val:
                continue
            for token in val.split():
                if token.startswith("#"):
                    target = token[1:]
                    if target not in ids:
                        errors.append(f"Dangling pointer {attr}='{token}' on <{elem.tag.replace(TEI_NS, '')}>")

    # Check Nigra div/@n matches TEI/@xml:id if applicable
    root_id = root.attrib.get(f"{XML_NS}id", "")
    if root_id.startswith("nigra-"):
        expected_n = root_id.replace("nigra-", "")
        for div in root.iter(f"{TEI_NS}div"):
            if div.attrib.get("type") == "poem":
                actual_n = div.attrib.get("n")
                if actual_n != expected_n:
                    errors.append(f"Mismatch: TEI/@xml:id='{root_id}' expects div/@n='{expected_n}', found '{actual_n}'")

    return errors

def main():
    tei_files = sorted(glob.glob(os.path.join("tei", "*.xml")))
    if not tei_files:
        print("No XML files found in ./tei/")
        sys.exit(1)

    total_errors = 0
    for path in tei_files:
        errs = check_file(path)
        if errs:
            print(f"[FAIL] {path}")
            for e in errs:
                print(f"   - {e}")
            total_errors += len(errs)
        else:
            print(f"[OK]   {path}")

    if total_errors:
        print(f"\nValidation finished with {total_errors} error(s).")
        sys.exit(1)
    print("\nAll TEI files passed well-formedness and internal pointer checks.")

if __name__ == "__main__":
    main()
