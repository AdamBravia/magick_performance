"""Release 3.1 (17 Dec 2026): the browser run on testerp still showed "Not permitted ... Flow Agent" after release 3.
Runs the read-rights list of site_read_permissions_2026_12 again, which now also holds Flow Agent. Rows a role
already has are skipped, so the other doctypes are not touched twice."""

from magick_performance.patches.site_read_permissions_2026_12 import execute  # noqa: F401
