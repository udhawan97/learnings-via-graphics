"""Exercise the coverage gate against real commits and the Git index."""
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

CHECK = Path(__file__).resolve().parents[1] / "scripts" / "check_coverage.py"


class CoverageCheck(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.git("init", "-q", "-b", "main")
        self.git("config", "user.name", "Newsletter fixture")
        self.git("config", "user.email", "fixture@example.invalid")
        self.write("archive.md", "# Archive\n")
        self.add_edition("original", "Engineering", "Files")
        self.commit("First edition")
        for revision in ("first repair", "second repair"):
            self.write("editions/original/lab.txt", revision)
            self.commit(revision)

    def git(self, *args):
        return subprocess.check_output(["git", *args], cwd=self.root, text=True).strip()

    def write(self, path, content):
        target = self.root / path
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(content, encoding="utf-8")

    def commit(self, title):
        self.git("add", ".")
        self.git("commit", "-qm", title)

    def add_edition(self, slug, desk, topic):
        for filename in ("brief.md", "index.html", "sources.md"):
            self.write(f"editions/{slug}/{filename}", "fixture\n")
        with (self.root / "archive.md").open("a", encoding="utf-8") as index:
            index.write(f"\n## {desk}\n\n### {topic}\n\n**[Brief](editions/{slug}/brief.md)**\n")

    def check(self, *args, expected=0):
        result = subprocess.run([sys.executable, str(CHECK), "--base", "HEAD", *args],
                                cwd=self.root, text=True, capture_output=True)
        self.assertEqual(result.returncode, expected, result.stdout + result.stderr)
        return result.stdout + result.stderr

    def test_repeated_lab_repair_is_held_unless_reader_impact_is_recorded(self):
        self.write("editions/original/lab.txt", "repair broken instructions")
        self.git("add", ".")
        self.assertIn("recent coverage", self.check(expected=1))
        self.assertIn("Editorial exception for review", self.check("--exception", "The published exercise now fails at step one."))

    def test_staged_mixed_issue_and_exact_commit_match(self):
        base = self.git("rev-parse", "HEAD")
        self.add_edition("hills", "Everyday life", "Map reading")
        self.add_edition("heat", "Frontier technology", "Heat pumps")
        self.write("issues/2026-11-15.md", "## Everyday life · Hill\n[Map](../editions/hills/brief.md)\n## Frontier technology · Heat\n[Heat](../editions/heat/brief.md)")
        self.link_issue("issues/2026-11-15.md")
        self.git("add", ".")
        self.write("issues/2026-11-15.md", "unstaged change")
        self.write("README.md", "unstaged change")
        staged = self.check()
        self.assertIn("heat, hills", staged)
        self.git("commit", "-qm", "Mixed issue")
        self.assertEqual(staged, self.check("--base", base, "--head", "HEAD"))

    def link_issue(self, path):
        self.write("README.md", f"[Latest](./{path})\n")
        with (self.root / "archive.md").open("a", encoding="utf-8") as index:
            index.write(f"\n[Issue]({path})\n")

    def test_new_issue_needs_a_link_from_both_entry_points(self):
        self.add_edition("hills", "Everyday life", "Map reading")
        self.commit("Add map lesson")
        path = "issues/2026-11-22.md"
        self.write(path, "## Engineering · Files\n[Files](../editions/original/brief.md)\n"
                         "## Everyday life · Hills\n[Map](../editions/hills/brief.md)\n")
        self.link_issue(path)
        self.git("add", path, "README.md")
        self.assertIn(f"archive.md must link to {path}", self.check("--exception", "Reprint", expected=1))
        self.git("add", "archive.md")
        self.check()
        self.write("README.md", f"[Last week](issues/2026-11-15.md)\n{path}\n")
        self.git("add", "README.md")
        self.assertIn(f"README.md must link to {path}", self.check(expected=1))

    def test_new_issue_needs_links_outside_comments_on_both_pages(self):
        self.add_edition("hills", "Everyday life", "Map reading")
        self.commit("Add map lesson")
        path = "issues/2026-11-22.md"
        self.write(path, "## Engineering · Files\n[Files](../editions/original/brief.md)\n"
                         "## Everyday life · Hills\n[Map](../editions/hills/brief.md)\n")
        self.link_issue(path)
        self.git("add", ".")
        for page in ("README.md", "archive.md"):
            with self.subTest(page=page):
                original = (self.root / page).read_text(encoding="utf-8")
                line = next(line for line in original.splitlines() if path in line)
                self.write(page, original.replace(line, f"<!--\n{line}\n-->"))
                self.git("add", page)
                self.assertIn(f"{page} must link to {path}", self.check("--exception", "Reprint", expected=1))
                self.write(page, original)
                self.git("add", page)
                self.check()

    def test_one_desk_issue_cannot_use_an_exception_to_skip_the_mix(self):
        self.write("issues/2026-11-15.md", "## Engineering · Files\n[Files](../editions/original/brief.md)")
        self.git("add", ".")
        self.assertIn("at least two sections", self.check("--exception", "Documented correction", expected=1))

    def test_issue_section_needs_a_reader_facing_headline(self):
        self.add_edition("hills", "Everyday life", "Map reading")
        self.write("issues/2026-11-15.md", "## Engineering\n[Files](../editions/original/brief.md)\n"
                   "## Everyday life · Hills\n[Map](../editions/hills/brief.md)\n")
        self.git("add", ".")
        self.assertIn("needs a headline", self.check(expected=1))

    def test_issue_filename_must_use_a_valid_iso_date(self):
        self.add_edition("hills", "Everyday life", "Map reading")
        issue = ("## Engineering · Files\n[Files](../editions/original/brief.md)\n"
                 "## Everyday life · Hills\n[Map](../editions/hills/brief.md)\n")
        self.write("issues/latest.md", issue)
        self.git("add", ".")
        self.assertIn("must use a valid YYYY-MM-DD date", self.check(expected=1))

    def test_issue_filename_rejects_an_impossible_calendar_date(self):
        self.add_edition("hills", "Everyday life", "Map reading")
        issue = ("## Engineering · Files\n[Files](../editions/original/brief.md)\n"
                 "## Everyday life · Hills\n[Map](../editions/hills/brief.md)\n")
        self.write("issues/2026-02-30.md", issue)
        self.git("add", ".")
        self.assertIn("must use a valid YYYY-MM-DD date", self.check(expected=1))

    def test_duplicate_issue_section_cannot_reuse_the_first_feature(self):
        self.add_edition("hills", "Everyday life", "Map reading")
        self.write("issues/2026-11-15.md", "## Engineering · Files\n[Files](../editions/original/brief.md)\n"
                   "## Everyday life · Hills\n[Map](../editions/hills/brief.md)\n"
                   "## Everyday life · Hills\n")
        self.git("add", ".")
        self.assertIn("duplicates section heading", self.check(expected=1))

    def test_date_only_reprint_and_cross_desk_footer(self):
        self.add_edition("hills", "Everyday life", "Map reading")
        issue = ("## Everyday life · Hills\n[Map](../editions/hills/brief.md)\n"
                 "## Engineering · Files\n[Files](../editions/original/brief.md)\n")
        self.write("issues/2026-11-15.md", issue)
        self.commit("Two featured stories")
        self.write("issues/2026-11-22.md", issue)
        self.link_issue("issues/2026-11-22.md")
        self.git("add", ".")
        self.assertIn("previous four issues", self.check(expected=1))
        self.write("issues/2026-11-22.md", "## Engineering · Files\n[Files](../editions/original/brief.md)\n"
                   "From the archives: [Map](../editions/hills/brief.md)\n")
        self.git("add", ".")
        self.assertIn("at least two sections", self.check(expected=1))

    def test_existing_brief_cannot_silently_disappear_from_counts(self):
        path = self.root / "archive.md"
        path.write_text(path.read_text().replace("**[Brief]", "[Brief]"))
        self.git("add", ".")
        self.assertIn("lost its archive entry", self.check(expected=1))

    def test_completed_edition_cannot_be_deleted_with_its_archive_entry(self):
        path = self.root / "archive.md"
        path.write_text("# Archive\n", encoding="utf-8")
        for child in (self.root / "editions/original").iterdir():
            child.unlink()
        (self.root / "editions/original").rmdir()
        self.git("add", ".")
        self.assertIn("cannot be removed",
                      self.check("--exception", "Documented maintenance", expected=1))

    def test_published_issue_cannot_be_deleted_with_an_exception(self):
        self.add_edition("hills", "Everyday life", "Map reading")
        issue = ("## Engineering · Files\n[Files](../editions/original/brief.md)\n"
                 "## Everyday life · Hills\n[Map](../editions/hills/brief.md)\n")
        path = self.root / "issues/2026-11-15.md"
        self.write(path.relative_to(self.root), issue)
        self.commit("Publish mixed issue")
        path.unlink()
        self.git("add", "-u")
        result = self.check("--exception", "Documented maintenance", expected=1)
        self.assertIn("Published issue issues/2026-11-15.md cannot be removed", result)

    def test_published_issue_keeps_its_archive_link_when_front_page_rotates(self):
        self.add_edition("hills", "Everyday life", "Map reading")
        issue = "issues/2026-11-15.md"
        self.write(issue, "## Engineering · Files\n[Files](../editions/original/brief.md)\n"
                          "## Everyday life · Hills\n[Map](../editions/hills/brief.md)\n")
        self.link_issue(issue)
        self.commit("Publish an indexed issue")
        base = self.git("rev-parse", "HEAD")
        archive = (self.root / "archive.md").read_text(encoding="utf-8")

        self.write("README.md", "[Browse all issues](archive.md#newsletter-issues)\n")
        self.git("add", "README.md")
        self.check()

        self.write("archive.md", archive.replace(f"[Issue]({issue})\n", ""))
        self.git("add", "archive.md")
        self.write("archive.md", archive)  # An unstaged restoration cannot hide the loss.
        error = f"archive.md must keep its link to published issue {issue}"
        self.assertIn(error, self.check(expected=1))
        self.assertIn(error, self.check("--exception", "Routine index cleanup", expected=1))
        self.git("commit", "-qm", "Lose an archive link")
        self.assertIn(error, self.check("--base", base, "--head", "HEAD", expected=1))

        self.write("archive.md", archive.replace(f"[Issue]({issue})", f"[Back issue](./{issue})"))
        self.git("add", "archive.md")
        self.check("--base", base)

    def test_commented_back_issue_is_not_an_archive_link(self):
        path = "issues/2026-11-15.md"
        self.write(path, "Published issue\n")
        self.link_issue(path)
        self.commit("Publish an indexed issue")
        archive = (self.root / "archive.md").read_text(encoding="utf-8")
        link = f"[Issue]({path})"
        for hidden in (f"Note <!-- {link} -->", f"Note <!--\n{link}\n-->", f"<!--\n{link}\n-->",
                       f"<!-- note --> {link}", f"[Issue]<!-- note -->({path})", f"<!--\n{link}"):
            with self.subTest(hidden=hidden):
                self.write("archive.md", archive.replace(link, hidden))
                self.git("add", "archive.md")
                self.write("archive.md", archive)
                self.assertIn(f"archive.md must keep its link to published issue {path}",
                              self.check("--exception", "Cleanup", expected=1))

        for visible in (f"Note <!-- {link} --> [Read](./{path}#story)",
                        f"Use `<!--` to start a comment.\n\n{link}\n\n<!-- Footer -->"):
            self.write("archive.md", archive.replace(link, visible))
            self.git("add", "archive.md")
            self.check()

        self.write("archive.md", archive.replace(link, f"<!-- {link} -->"))
        self.commit("Fixture: previously unlisted issue")
        self.write("archive.md", archive.replace(link, ""))
        self.git("add", "archive.md")
        self.check()

    def test_published_issue_cannot_be_renamed(self):
        self.add_edition("hills", "Everyday life", "Map reading")
        issue = ("## Engineering · Files\n[Files](../editions/original/brief.md)\n"
                 "## Everyday life · Hills\n[Map](../editions/hills/brief.md)\n")
        self.write("issues/2026-11-15.md", issue)
        self.commit("Publish mixed issue")
        self.git("mv", "issues/2026-11-15.md", "issues/2026-11-22.md")
        result = self.check(expected=1)
        self.assertIn("Published issue issues/2026-11-15.md cannot be removed", result)

    def test_same_edition_cannot_be_indexed_twice_under_one_topic(self):
        with (self.root / "archive.md").open("a", encoding="utf-8") as index:
            index.write("\n**[Duplicate](editions/original/brief.md)**\n")
        self.git("add", ".")
        self.assertIn("indexed more than once", self.check(expected=1))

    def test_archive_resource_link_must_exist(self):
        with (self.root / "archive.md").open("a", encoding="utf-8") as index:
            index.write("\n- **Try:** [missing card](editions/original/missing-card.md)\n")
        self.git("add", ".")
        self.assertIn("archive.md links to missing file editions/original/missing-card.md",
                      self.check(expected=1))

    def test_archive_resource_link_accepts_staged_file_and_fragment(self):
        self.write("editions/original/card.md", "# Exercise\n")
        with (self.root / "archive.md").open("a", encoding="utf-8") as index:
            index.write("\n- **Try:** [exercise](editions/original/card.md#step-one)\n")
        self.git("add", ".")
        self.check("--exception", "The published exercise needs its missing card.")

    def test_renaming_the_question_under_the_same_recent_topic_does_not_rotate_it(self):
        self.add_edition("same", "Engineering", "Files")
        self.git("add", ".")
        self.assertIn("least-covered", self.check(expected=1))


    def test_archive_cross_references_and_template_links_are_not_editions(self):
        self.add_edition("hills", "Everyday life", "Map reading")
        with (self.root / "archive.md").open("a", encoding="utf-8") as index:
            index.write("[Back issue](editions/original/brief.md) · [Template](editions/_template/brief.md)\n")
        self.git("add", ".")
        self.assertIn("Newly indexed editions | hills", self.check())

    def test_navigation_maintenance_does_not_add_an_edition_or_reset_history(self):
        self.write("README.md", "[A reprint](editions/original/brief.md)")
        self.commit("Feature an older story")
        self.assertIn("Newly indexed editions | none", self.check())
        self.write("editions/original/lab.txt", "routine maintenance again")
        self.git("add", ".")
        self.assertIn("recent coverage", self.check(expected=1))


if __name__ == "__main__":
    unittest.main()
