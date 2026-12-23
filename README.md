# PDF Content Credentials

**PCC-01 · A Controlled Comparison of Standalone and ZIP Delivery**  
Brendon R. Coleman · 23 December 2026 · Research note and replication package · v0.1.0

[Version DOI 10.5281/zenodo.25553774](https://doi.org/10.5281/zenodo.25553774) · [Zenodo record](https://zenodo.org/records/25553774) · [Release files](https://github.com/noblebrendon-cloud/pdf-content-credentials/releases/tag/v0.1.0) · [Rights](RIGHTS.txt)

What changes when the same PDF travels alone and inside a ZIP? One batch through the private ChatGPT Library contained three synthetic documents and one archive of those same bytes. All three PDFs delivered individually gained a linked C2PA manifest store. The archive and each of its members came back unchanged.

| Primary document | Original bytes | Standalone bytes | Gain | Archived member |
| --- | ---: | ---: | ---: | ---: |
| Statement | 4,140 | 29,103 | 24,963 | 4,140 |
| Register | 25,350 | 50,317 | 24,967 | 25,350 |
| Graphics | 3,210 | 28,166 | 24,956 | 3,210 |

The four pages matched exactly within each of two renderers at 96 and 144 dpi. The two text extractors also matched their respective baselines. A changed link destination in a separate control survived both checks undetected. An exploratory test with unsigned PDFs reproduced a title and author discrepancy across readers by varying the latest trailer’s document information reference.

## Compare the paper with its own reading copy

The paper itself was tested after the primary analysis. Download both PDFs to compare them. The original has 79,068 bytes. The returned copy retains that prefix and has 24,987 more bytes, comprising 24,294 bytes of C2PA data and 693 bytes of surrounding PDF structure. All four pages matched on the tested measures. This check is separate from the three primary pairs.

| File | Role |
| --- | --- |
| [PCC-01-Research-Note-v0.1.0.pdf](PCC-01-Research-Note-v0.1.0.pdf) | Reference note, identical to the PDF inside the ZIP |
| [PCC-01-Reading-Copy-v0.1.0.pdf](PCC-01-Reading-Copy-v0.1.0.pdf) | Standalone returned copy with the embedded credentials, distinguished by filename |
| [PCC-01-v0.1.0.zip](PCC-01-v0.1.0.zip) | Frozen package with the protocol, source, test data, actual captures, results and offline replay |

The December 22 study snapshot retains its original private preparation and draft labels, including in its internal citation. The author authorized public distribution of that exact snapshot on December 23. Use the citation here for this publication. GitHub’s automatically generated source archives contain the repository wrapper and have their own digests.

## Verification

From the repository root with Python 3.12, the standard library can check all three files, the internal inventory and the relationship between the two PDFs.

```sh
python3 -I -B verify.py
```

The complete replay also needs the packages and Poppler tools in the ZIP’s requirements.txt and ENVIRONMENT.md. Use the recorded toolchain to compare exact output fingerprints.

```sh
python3 -I -B verify.py --replay
```

The replay runs 19 tests, checks six primary comparisons and six controls, repeats two exploratory comparisons, then compares the two copies of the note. The captured service event is fixed. No fresh uploads occur. See [SHA256SUMS.txt](SHA256SUMS.txt) for exact identities.

## Interpretation

One account, one primary batch and one shared ZIP limit generalization. Two reads of each saved version agreed. They cannot locate a processing stage. The detector checks an embedded-file structure. It does not validate digital signatures, trust chains, provenance claims or authorship. Identical page images do not establish semantic equivalence. This research note has not undergone peer review.

Brendon R. Coleman set the question and scope and authorized release. An AI agent designed and implemented the tests, performed transfers and measurements, and drafted the note. No human-subject materials or application source from the originating projects are included.

## Citation

Coleman, B. R. (2026, December 23). *PDF Content Credentials: A Controlled Comparison of Standalone and ZIP Delivery* (PCC-01, version 0.1.0) [Research note and replication package]. Zenodo. [https://doi.org/10.5281/zenodo.25553774](https://doi.org/10.5281/zenodo.25553774) · [BibTeX](CITATION.bib)

The [all-versions DOI](https://doi.org/10.5281/zenodo.25553773) follows the newest version.

© 2026 Brendon R. Coleman. All rights reserved. See [RIGHTS.txt](RIGHTS.txt) for third-party notices.
