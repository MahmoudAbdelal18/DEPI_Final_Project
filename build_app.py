"""Builds Stroke_Risk_Explorer.html from the template and the two exported models.
Run:  python build_app.py   (needs app_template.html, model1_export.json, model2_export.json in the same folder)"""
import json

template = open("app_template.html", encoding="utf-8").read()
spec1 = json.load(open("model1_export.json"))
spec2 = json.load(open("model2_export.json"))
html = (template
        .replace("/*SPEC*/", json.dumps(spec1, separators=(",", ":")))
        .replace("/*SPEC2*/", json.dumps(spec2, separators=(",", ":"))))
open("Stroke_Risk_Explorer.html", "w", encoding="utf-8").write(html)
print("Stroke_Risk_Explorer.html written:", round(len(html) / 1024), "KB")
