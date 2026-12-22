#!/usr/bin/env python3
"""Convert an archive.org _djvu.xml file to plain text (1 line / line)."""
import sys, xml.etree.ElementTree as ET

def main(path):
    ctx = ET.iterparse(path, events=("end",))
    out = []
    for ev, el in ctx:
        if el.tag == "LINE":
            txt = " ".join((w.text or "") for w in el.iter("WORD")).strip()
            if txt:
                out.append(txt)
            el.clear()
        elif el.tag == "PARAGRAPH":
            out.append("")
            el.clear()
    print("\n".join(out))

if __name__ == "__main__":
    main(sys.argv[1])
