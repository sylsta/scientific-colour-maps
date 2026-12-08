PLUGINNAME = scientific_color_maps
VERSION = $(shell sed -n 's/^version=//p' $(PLUGINNAME)/metadata.txt)
ZIPFILE = $(PLUGINNAME).$(VERSION).zip

# Release settings
GITHUB_REPO = sylsta/scientific-colour-maps
RELEASE_BRANCH = main
TAG = $(VERSION)

.PHONY: help pylint pep8 flake test test-qgis changelog docs docs-serve zip release-check release

help:
	@echo "Please use \`make <target>' where <target> is one of"
	@echo "  pep8           check Python code with pycodestyle (formerly pep8)"
	@echo "  pylint         check Python code with pylint"
	@echo "  flake          check Python code with flake8"
	@echo "  test           run unit tests (no QGIS needed)"
	@echo "  test-qgis      run tests that need QGIS (from a QGIS Python environment)"
	@echo "  changelog      write the changelog of metadata.txt from CHANGELOG.md (with dates)"
	@echo "  docs           build the documentation in site/ (stops on any warning)"
	@echo "  docs-serve     preview the documentation on http://127.0.0.1:8000"
	@echo "  zip            build zip package"
	@echo "  release-check  check that version $(VERSION) can be released (changes nothing)"
	@echo "  release        tag version $(VERSION) and push the tag: the CI publishes it (PUBLISH.md)"


pep8:
	@pycodestyle --max-line-length=100 $(PLUGINNAME)


pylint:
	@pylint --disable=C0103,C0415,E0401,R0903,W0201 $(PLUGINNAME)


flake:
	@flake8 $(PLUGINNAME)


test:
	python3 -m pytest -o addopts="" tests/unit


test-qgis:
	python3 -m pytest -o addopts="" tests/qgis


changelog:
	python3 scripts/update_metadata_changelog.py


# documentation (help/, mkdocs.yml), published by Read the Docs
docs:
	python3 -m mkdocs build --strict


docs-serve:
	python3 -m mkdocs serve


# Scientific colour maps (Fabio Crameri): the whole release is kept in the
# repository, but the zip only takes what the plugin uses (QGIS colour ramps,
# SVG previews, TXT colour tables and the PDFs: licence, README, thank you).
# Images and files for other software would exceed the 25 MB of plugins.qgis.org.
COLOR_MAPS_DIR = $(PLUGINNAME)/resources/ScientificColourMaps9

zip:
	rm -f ${ZIPFILE}
	zip -9r $(ZIPFILE) $(PLUGINNAME)/* -x "*.git/*" "*.idea/*" "*.gitignore" "*pyc" "*__pycache__/*" "*doc/*" "*config/custom.ini" "*resources.qrc" "*Makefile" "*symbology-style.db" "*user-history.db" "*i18n/*.sh" "*stats/*" "$(COLOR_MAPS_DIR)/*"
	find $(COLOR_MAPS_DIR) -type f \( -name "*QGIS.xml" -o -name "*.svg" -o -name "*.txt" -o -name "*.pdf" \) | LC_ALL=C sort | zip -9 -q $(ZIPFILE) -@
	@echo "Successfully zipped to" $(ZIPFILE) "($$(du -h $(ZIPFILE) | cut -f1))"


# -- Release --------------------------------------------------------------
# `make release` only checks the version and pushes its tag to GitLab (origin).
# The CI does the rest (see PUBLISH.md): the tag pipeline runs the tests (QGIS 3
# and QGIS 4), builds the zip and scans it, then copies the tag to GitHub, where
# .github/workflows/release.yml creates the GitHub release and publishes the
# zip on plugins.qgis.org.

release-check:
	@test -n "$(VERSION)" || { echo "ERROR: no version= line in $(PLUGINNAME)/metadata.txt"; exit 1; }
	@echo "$(VERSION)" | grep -Eq '^[0-9]+\.[0-9]+\.[0-9]+$$' || { echo "ERROR: version=$(VERSION): X.Y.Z expected (the GitHub workflow only runs for such tags)"; exit 1; }
	@python3 scripts/update_metadata_changelog.py --check || { echo "ERROR: CHANGELOG.md needs a '## $(VERSION) - YYYY-MM-DD' section, copied into metadata.txt by make changelog (then commit)"; exit 1; }
	@test "$$(git rev-parse --abbrev-ref HEAD)" = "$(RELEASE_BRANCH)" || { echo "ERROR: not on branch $(RELEASE_BRANCH)"; exit 1; }
	@test -z "$$(git status --porcelain)" || { echo "ERROR: uncommitted or untracked files, commit or remove them first:"; git status --short; exit 1; }
	@git fetch --quiet origin $(RELEASE_BRANCH)
	@test "$$(git rev-parse HEAD)" = "$$(git rev-parse origin/$(RELEASE_BRANCH))" || { echo "ERROR: local $(RELEASE_BRANCH) differs from origin, pull or push first"; exit 1; }
	@! git rev-parse -q --verify "refs/tags/$(TAG)" >/dev/null || { echo "ERROR: tag $(TAG) already exists, bump version= in metadata.txt"; exit 1; }
	@test -z "$$(git ls-remote --tags origin refs/tags/$(TAG))" || { echo "ERROR: tag $(TAG) already exists on GitLab, bump version= in metadata.txt"; exit 1; }
	@echo "OK: version $(TAG) ($$(git rev-parse --short HEAD)) can be released"


release: release-check
	git tag -a "$(TAG)" -m "Version $(TAG)"
	git push origin "refs/tags/$(TAG)"
	@echo "Tag $(TAG) pushed to GitLab. Follow the tag pipeline on GitLab, then the workflow"
	@echo "'Release on plugins.qgis.org' on https://github.com/$(GITHUB_REPO)/actions (see PUBLISH.md)."
