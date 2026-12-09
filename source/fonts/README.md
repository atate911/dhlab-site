Static instances of Archivo (wght/wdth) cut from public/font-archivo.woff2 with fontTools, for the PDF generator
(source/documents.py), which cannot use variable fonts. Archivo is licensed under the SIL Open Font License 1.1
(Archivo-OFL.txt); it declares no Reserved Font Name. Instances: Regular 400/100, Medium 560/100,
Title 640/86, Display 700/72 (weight/width), matching the site's type tokens.

For the technical publications (`source/briefs.py`):
- **Data Haven Serif** (Regular, Semibold, Italic) is the body face. These are static instances of Source Serif 4 at
  opsz 10, cut from `public/font-source-serif*.woff2` and renamed because Source Serif reserves the name "Source"
  (`DataHavenSerif-OFL.txt`).
- **DejaVu Serif** supplies mathematical symbols the house faces lack (`DejaVu-LICENSE.txt`).
