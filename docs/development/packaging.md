# Packaging and deployment

## Packaging

The plugin zip is built with `make zip`, from the working tree:

```bash
make zip    # scientific_color_maps.X.Y.Z.zip
```

The repository keeps the whole release of the Scientific colour maps (Fabio Crameri), but the zip
only takes what the plugin uses from it: the QGIS colour ramps (`*_QGIS.xml`), the SVG previews,
the TXT colour tables and the PDFs (licence, README, thank you). The images and the files for other
software would exceed the 25 MB accepted by plugins.qgis.org. This is why the zip is not built with
qgis-plugin-ci, which would take the whole folder.

## Release a version

1 released version = 1 git tag `X.Y.Z` (without `v`), pushed to the GitLab Huma-Num repository. The
continuous integration does the rest: tests in QGIS 3 (Qt5) and QGIS 4 (Qt6), zip, security scan,
copy of the tag to GitHub, GitHub release and upload to plugins.qgis.org.

In short:

1. add a `## X.Y.Z - YYYY-MM-DD` section to `CHANGELOG.md`, set `version=X.Y.Z` in `metadata.txt`,
   then run `make changelog`;
2. commit and push to `main`, wait for a green pipeline;
3. `make release`: checks the version, then creates and pushes the tag.

The whole procedure, the one-time setup of GitLab and GitHub and what to do when something goes
wrong are described in `PUBLISH.md`, at the root of the repository.
