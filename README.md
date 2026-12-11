# license-new

A dependency that was not in the last requirements file. license-new prints the new package and the license name from a local allow file.

```
python license-new.py req.txt old.txt lic.txt
```

```
new: flask Apache-2.0
```

It does not install anything and it does not call PyPI. A new package missing from the license file is printed as unknown license. Exit code is 1 when any new package appears.

```
python test_license-new.py
```

Standard library only.

What is not built yet is in [ROADMAP.md](ROADMAP.md): Reading license text out of an installed dist-info directory.
