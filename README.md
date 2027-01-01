# Before the Flower Became Freedom
**A Digital Edition of *Fior di tomba* (Nigra 19, Versions A–G & I) and Its Comparative Evolutions**

*Course:* Text as Data 2026–27 (University of Antwerp)  
*Instructors:* Mike Kestemont & Sofie Moors  

## Core Argument
This digital edition argues that the "flower on the grave" motif is best understood as a **modular narrative unit** rather than proof of direct, unbroken descent from a single nineteenth-century ballad to the partisan anthem *Bella ciao*.

## Repository Structure
```text
before-the-flower-became-freedom/
├── README.md
├── LICENSE
├── tei/
│   ├── La_belle_se_siet_au_pied_de_la_tour.xml
│   ├── fior_di_tomba_nigra19A.xml
│   ├── fior_di_tomba_nigra19B.xml
│   ├── fior_di_tomba_nigra19C.xml
│   ├── fior_di_tomba_nigra19D.xml
│   ├── fior_di_tomba_nigra19E.xml
│   ├── fior_di_tomba_nigra19F.xml        # Fixed: div/@n="19F"
│   ├── fior_di_tomba_nigra19G.xml
│   ├── fior_di_tomba_nigra19H.xml
│   ├── fior_di_tomba_nigra19I.xml
│   ├── bella_ciao_delle_mondine.xml      # Metadata & analysis only (lyrics omitted)
│   ├── bella_ciao_1964_version.xml       # Metadata & analysis only (lyrics omitted)
│   ├── manu_chao_bella_ciao.xml          # Metadata & analysis only (lyrics omitted)
│   ├── blake_bella_ciao.xml              # Metadata & analysis only (lyrics omitted)
│   ├── La_casa_de_papel_bella_ciao.xml   # Metadata & analysis only (lyrics omitted)
│   └── bella_ciao_becky_g.xml            # Metadata & analysis only (lyrics omitted)
├── images/                               # Place public-domain page screenshots here
└── scripts/
    └── validate_tei.py                   # Well-formedness, ID, and motif-pointer check
```

## Encoding and motif taxonomy
* Primary ballads (Nigra 19, A–G & I) retain line-level editorial numbering, `<caesura/>`, speaker tags, and motif pointers (`#m_awakening`, `#m_burial`, `#m_flower`, `#m_passersby`, `#m_cause`).
* Editorial notes flag textual anomalies explicitly (for example, the *Le due tombe* closing passage in `19F` and orthographic/linguistic variants in modern adaptations).
```

```
## Validation & Deployment
Run TEI checks from the repository root before committing or archiving:
python3 scripts/validate_tei.py
GitHub: https://github.com/elettradegioia-art/Before-the-flower-became-freedom.git
Zenodo:
```

```
## Rights, Licensing & Copyright Policy
Public-domain sources & facsimiles: Nineteenth-century witnesses (e.g., Nigra 1888) are treated as public domain; faithful reproductions belong in images/.
Encoding, scripts & commentary: Licensed under CC BY-NC-ND 4.0 (see LICENSE).
Copyright-sensitive & modern witnesses: Files for mondine, the 1964 partisan version, Manu Chao, Blake, La casa de papel, and Becky G contain metadata, provenance notes, and analytical commentary only (full lyrics omitted).
```

```
## AI disclosure
Chat GPT and Claude AI tools have been used to assist with initial TEI structuring, metadata normalization and validation scripting. All transcriptions, motif annotations, dates and rights claims require editorial verification against primary sources. 
```
