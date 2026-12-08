"""Produce a portable flat table and reconcile it to the ministry workbook."""
import csv
import json
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent
LEVELS = ("doctorate", "master", "bachelor", "associate")


def main():
    with (ROOT / "source_114_116-4.csv").open(encoding="utf-8-sig", newline="") as source:
        rows = list(csv.reader(source))
    if rows[3][3:5] != ["國籍", "總計"] or rows[3][7:19:3] != ["博士班", "碩士班", "學士班", "專科"]:
        raise ValueError("Source column layout changed")
    published = [int(rows[5][index]) for index in range(4, 19)]
    schools = {}
    subtotal = {}
    detail = {}
    records = []
    for row in rows[7:]:
        if not row or not any(row):
            continue
        if row[2].strip():
            code, school = row[1:3]
            if code in schools:
                raise ValueError(f"Repeated school {code}")
            schools[code] = school
            subtotal[code] = list(map(int, row[4:19]))
            detail[code] = Counter()
        country = row[3].strip()
        if not country:
            continue
        values = list(map(int, row[4:19]))
        if min(values) < 0 or any(values[i] != values[i+1] + values[i+2] for i in range(0, 15, 3)):
            raise ValueError(f"Invalid counts in {code} {country}")
        if any(values[i] != sum(values[i+3:15:3]) for i in range(3)):
            raise ValueError(f"Degree counts do not sum in {code} {country}")
        detail[code].update(dict(enumerate(values)))
        records.append(dict(zip(("code", "school", "country", "total", *LEVELS),
                                (code, school, country, values[0], *values[3:15:3]))))
    if len({(r["code"], r["country"]) for r in records}) != len(records):
        raise ValueError("Repeated school-country key")
    if any([detail[code][i] for i in range(15)] != totals for code, totals in subtotal.items()):
        raise ValueError("School totals disagree")
    if [sum(counts[i] for counts in detail.values()) for i in range(15)] != published:
        raise ValueError("National totals disagree")
    ind = [r for r in records if r["country"] == "印尼"]
    national = {key: sum(r[key] for r in ind) for key in ("total", *LEVELS)}
    ntou, = [r for r in ind if r["school"] == "國立臺灣海洋大學"]
    assert national["total"] == 6025 and ntou["total"] == 36
    assert national["associate"] == 2 and ntou["master"] + ntou["doctorate"] == 32
    with (ROOT / "school_country.csv").open("w", encoding="utf-8-sig", newline="") as target:
        writer = csv.DictWriter(target, fieldnames=list(records[0]))
        writer.writeheader()
        writer.writerows(records)
    audit = {"national_all": published[0], "national_indonesia": national,
             "ntou_indonesia": ntou, "country_school_rows": len(records),
             "indonesia_schools": len(ind), "audited_school_subtotals": len(schools)}
    (ROOT / "audit.json").write_text(json.dumps(audit, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps(audit, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
