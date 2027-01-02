"""
Guardrail suite — data-boar-site.  **This is NOT a toy project.**

Inviolable gates (see docs/adr/ADR-0001). Run in CI and by the local gates
(scripts/pre-commit = fast subset · scripts/check-all.sh = full). NEVER weaken
or remove a guardrail — add, never subtract.

Categories:
  anti_regression  — the live form must post to HubSpot; bilingual intact; robots/sitemap; CNAME.
  security         — no committed secrets; external links carry rel=noopener; no dangerous JS sinks.
  supply_chain (3) — (1) GitHub Actions pinned to a full SHA; (2) external-resource allowlist;
                     (3) form submits only to the HubSpot endpoint allowlist.
  anti_overclaim   — forbidden absolute/legal-conclusion claims (evidence, not legal conclusion).
  anti_llm_decision— no LLM/generative model "decides" findings; keep the deterministic/no-LLM posture.
  hitl             — commits carry NO tool co-authorship (`Co-Authored-By: <tool>`) nor session
                     trailers; the HITL is the sole author (SSH-signed, enforced by the ruleset).
"""
import glob
import os
import re
import subprocess
import sys
import tempfile
import unittest
from html.parser import HTMLParser
from pathlib import Path
from typing import ClassVar

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HTML_FILES = sorted(
    glob.glob(os.path.join(ROOT, "*.html"))
    + glob.glob(os.path.join(ROOT, "casos", "*.html"))
)


EN_FILES = sorted(
    glob.glob(os.path.join(ROOT, "en", "*.html"))
    + glob.glob(os.path.join(ROOT, "en", "casos", "*.html"))
)


def _read(path):
    with open(path, encoding="utf-8", errors="replace") as fh:
        return fh.read()


def _html(include_en=False):
    """Keys are paths relative to repo root (forward slashes).

    The generated English pages (en/) are left out by default: the structural tests
    (chrome sync, bilingual parity) are about the PT source pages. The content tests
    (overclaim, LLM, external links) ask for them with include_en=True.
    """
    out = {}
    for p in HTML_FILES + (EN_FILES if include_en else []):
        rel = os.path.relpath(p, ROOT).replace("\\", "/")
        out[rel] = _read(p)
    return out


def _git(*args):
    return subprocess.run(
        ["git", "-C", ROOT, *args], capture_output=True, text=True, check=False
    ).stdout


class AntiRegression(unittest.TestCase):
    def test_form_config_has_real_hubspot_values(self):
        """Regression guard for the empty-form-config bug (#22): the form must post to HubSpot."""
        cfg = _read(os.path.join(ROOT, "js", "form-config.js"))
        self.assertRegex(cfg, r"portalId:\s*['\"]\d{6,}['\"]", "portalId vazio/ausente")
        self.assertRegex(
            cfg, r"demoFormGuid:\s*['\"][0-9a-f-]{20,}['\"]", "demoFormGuid vazio/ausente"
        )

    def test_pages_deploy_queues_and_avoids_unquoted_secret_heredoc(self):
        """#22 race + #68 JS injection: never cancel mid-inject; never <<EOF with secrets."""
        wf = _read(os.path.join(ROOT, ".github", "workflows", "pages-deploy.yml"))
        self.assertRegex(
            wf,
            r"cancel-in-progress:\s*false",
            "pages concurrency must queue (#22) — cancel mid-inject published empty form-config",
        )
        self.assertNotRegex(
            wf,
            r"<<EOF\b",
            "unquoted heredoc expands secrets into JS (#68) — use json.dumps / <<'PY'",
        )
        self.assertIn("json.dumps", wf)
        self.assertIn("refusing deploy", wf)

    def test_security_yml_osv_scanner_job_is_sha256_pinned(self):
        """#91: osv-scanner v2.6.0 checksum pin (keen-platypus / issue comment)."""
        wf = _read(os.path.join(ROOT, ".github", "workflows", "security.yml"))
        self.assertIn("osv-scanner:", wf)
        self.assertIn("2.6.0", wf)
        self.assertIn(
            "ca69b3d3cd08f889a49dc0a383122f71cc528b83803671df5fd874d97485b108",
            wf,
        )
        self.assertIn("--allow-no-lockfiles", wf)
        chk = _read(os.path.join(ROOT, "scripts", "check-all.sh"))
        self.assertIn("--skip-osv-scanner", chk)
        self.assertIn("--allow-no-lockfiles", chk)

    def test_ensure_osv_scanner_does_not_promote_binary_on_bad_sha256(self):
        """PR #94: checksum fail must return 1 before mv into scripts/.cache/osv-scanner."""
        src = _read(os.path.join(ROOT, "scripts", "check-all.sh"))
        ver = re.search(r'^OSV_VER="([^"]+)"', src, flags=re.MULTILINE)
        sha = re.search(r'^OSV_SHA256="([^"]+)"', src, flags=re.MULTILINE)
        self.assertTrue(ver and sha)
        assert ver is not None and sha is not None
        start = src.index("ensure_osv_scanner() {")
        end = src.index('\nif [ "$SKIP_OSV"', start)
        fn = src[start:end]
        body = fn[fn.index("{") + 1 :].rstrip().removesuffix("}")
        idx_if = body.rfind("if ! echo")
        idx_sum = body.rfind("sha256sum -c -")
        idx_mv = body.find('mv "$OSV_CACHE/osv-scanner.download"')
        self.assertGreater(idx_if, -1)
        self.assertGreater(idx_sum, idx_if)
        self.assertGreater(idx_mv, idx_sum)
        between = body[idx_if:idx_mv]
        self.assertIn("return 1", between)
        self.assertRegex(between, r"if !")

        with tempfile.TemporaryDirectory() as td:
            cache = Path(td) / "cache"
            bindir = Path(td) / "bin"
            cache.mkdir()
            bindir.mkdir()
            curl = bindir / "curl"
            curl.write_text(
                "#!/bin/sh\n"
                "out=\n"
                "while [ $# -gt 0 ]; do\n"
                '  if [ "$1" = "-o" ]; then shift; out=$1; fi\n'
                "  shift\n"
                "done\n"
                'printf "tampered-not-osv\\n" > "$out"\n',
                encoding="utf-8",
            )
            curl.chmod(0o755)
            # Must shadow a real /usr/bin/osv-scanner so we actually hit curl+sha256.
            fake_osv = bindir / "osv-scanner"
            fake_osv.write_text(
                '#!/bin/sh\necho "osv-scanner version: 0.0.0-not-pinned"\n',
                encoding="utf-8",
            )
            fake_osv.chmod(0o755)
            wrapper = Path(td) / "run.sh"
            wrapper.write_text(
                "#!/usr/bin/env bash\n"
                "set -uo pipefail\n"
                f"OSV_VER={ver.group(1)!r}\n"
                f"OSV_SHA256={sha.group(1)!r}\n"
                f"OSV_CACHE={str(cache)!r}\n"
                "ensure_osv_scanner() {\n"
                f"{body}\n"
                "}\n"
                "ensure_osv_scanner\n"
                "exit $?\n",
                encoding="utf-8",
            )
            env = os.environ.copy()
            env["PATH"] = f"{bindir}{os.pathsep}/usr/bin{os.pathsep}/bin"
            proc = subprocess.run(
                ["bash", str(wrapper)],
                cwd=td,
                env=env,
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertNotEqual(proc.returncode, 0, proc.stderr)
            self.assertFalse((cache / "osv-scanner").exists())
            self.assertFalse((cache / "osv-scanner").is_file())

    def test_pages_deploy_rejects_unpinned_upload_pages_artifact_v3(self):
        """Keep Pages SHA-pin regression next to the concurrency test above."""
        wf = _read(os.path.join(ROOT, ".github", "workflows", "pages-deploy.yml"))
        # Transitive pin: v3.0.1 composite used upload-artifact@v4 (org policy fail).
        self.assertNotIn(
            "56afc609e74202658d3ffba0e8f6dda462b719fa",
            wf,
            "upload-pages-artifact v3.0.1 calls unpinned upload-artifact@v4",
        )
        self.assertIn("fc324d3547104276b827a68afc52ff2a11cc49c9", wf)
        self.assertIn("include-hidden-files: true", wf)
        self.assertIn("bbbca2ddaa5d8feaa63e36b76fdaad77386f024f", wf)

    def test_wheelhouse_docs_use_exclusive_index_url(self):
        """#69: never recommend --extra-index-url (dependency confusion with PyPI)."""
        src = _read(os.path.join(ROOT, "scripts", "build-wheelhouse-index.py"))
        self.assertNotRegex(
            src,
            r"pip\s+install\s+[^\n]*--extra-index-url",
            "install examples must not use --extra-index-url (merges PyPI)",
        )
        self.assertRegex(
            src,
            r"pip\s+install\s+--index-url\s+https://databoar\.com\.br/simple/",
        )
        self.assertIn("dependency confusion", src.lower())

    def test_wheelhouse_install_pages_use_exclusive_index_url(self):
        """#69 applies to the per-OS install notes too, not only to the script."""
        for rel in ("opensource.html", os.path.join("docs", "WHEELHOUSE_BSD_HAIKU.md")):
            txt = _read(os.path.join(ROOT, rel))
            self.assertNotRegex(
                txt,
                r"pip\s+install\s+[^\n]*--extra-index-url",
                f"{rel}: install examples must not use --extra-index-url",
            )
            self.assertRegex(
                txt,
                r"pip\s+install\s+--index-url\s+https://databoar\.com\.br/simple/",
                f"{rel}: expected the exclusive --index-url install example",
            )

    def test_bilingual_panels_present(self):
        for name, txt in _html().items():
            if name in ("privacidade.html", "opensource.html", "login.html",
                        "solucao.html", "agende-demonstracao.html", "index.html",
                        "praticas-de-engenharia.html"):
                self.assertIn('data-lang-panel="pt-BR"', txt, f"{name}: sem painel pt-BR")
                self.assertIn('data-lang-panel="en"', txt, f"{name}: sem painel en")

    def test_robots_and_sitemap_exist(self):
        self.assertTrue(os.path.isfile(os.path.join(ROOT, "robots.txt")))
        self.assertTrue(os.path.isfile(os.path.join(ROOT, "sitemap.xml")))

    def test_cname_is_canonical(self):
        cname = _read(os.path.join(ROOT, "CNAME")).strip()
        self.assertEqual(cname, "databoar.com.br")

    def _normalize_chrome(self, rel: str, block: str) -> str:
        """Strip casos/ ``../`` prefix so nested pages compare equal to root."""
        if rel.startswith("casos/"):
            block = block.replace('href="../', 'href="').replace('src="../', 'src="')
        return block

    def test_footer_block_identical_across_pages(self):
        """Single canonical <footer> — fails on structural drift (no build pipeline).

        Nested pages (casos/) may use a ``../`` prefix on relative href/src; that is
        stripped before comparison. Absolute URLs and panel markup must match.
        Source of truth: partials/site-chrome/footer.html (+ sync-site-chrome.py).
        """
        footer_re = re.compile(r"<footer\b[^>]*>.*?</footer>", re.DOTALL | re.IGNORECASE)

        pages = _html()
        self.assertIn("index.html", pages)
        m = footer_re.search(pages["index.html"])
        self.assertIsNotNone(m, "index.html: sem <footer>")
        assert m is not None
        canon = self._normalize_chrome("index.html", m.group(0))
        self.assertIn("docs/MAP.pt_BR.md", canon, "Documentação pt-BR deve apontar para MAP.pt_BR.md")
        self.assertIn("docs/MAP.md", canon, "Docs en deve apontar para MAP.md")
        self.assertNotIn("docs/README.md", canon)
        self.assertIn("footer-brand", canon, "canônico inclui coluna logo/blurb")
        self.assertIn("casos-de-uso", canon)
        self.assertIn('href="verticais.html"', canon, "footer Recursos deve apontar Verticais")

        for rel, html in sorted(pages.items()):
            if "<footer" not in html.lower():
                continue
            fm = footer_re.search(html)
            self.assertIsNotNone(fm, f"{rel}: sem <footer>")
            assert fm is not None
            got = self._normalize_chrome(rel, fm.group(0))
            self.assertEqual(
                got,
                canon,
                f"{rel}: <footer> diverge do canônico (index.html / partials)",
            )

    def test_nav_links_identical_across_pages(self):
        """Single canonical #site-nav — sector pages under Verticais, not one-off links."""
        nav_re = re.compile(
            r'<nav\s+class="links"\s+id="site-nav"\s*>.*?</nav>',
            re.DOTALL | re.IGNORECASE,
        )
        pages = _html()
        self.assertIn("index.html", pages)
        m = nav_re.search(pages["index.html"])
        self.assertIsNotNone(m, "index.html: sem #site-nav")
        assert m is not None
        canon = self._normalize_chrome("index.html", m.group(0))
        self.assertNotIn("verticais.html", canon, "Verticais fica no footer Recursos, não no #site-nav")
        self.assertIn("faq.html", canon)
        self.assertIn("casos-de-uso-en", canon)

        for rel, html in sorted(pages.items()):
            nm = nav_re.search(html)
            self.assertIsNotNone(nm, f"{rel}: sem #site-nav")
            assert nm is not None
            got = self._normalize_chrome(rel, nm.group(0))
            self.assertEqual(
                got,
                canon,
                f"{rel}: #site-nav diverge do canônico (rode sync-site-chrome.py)",
            )

    def test_announce_and_nav_cta_contract(self):
        """Brown .announce on every page; Agendar only there; .nav-cta = Login + lang."""
        pages = _html()
        self.assertIn("index.html", pages)

        def class_block(html: str, class_name: str) -> str | None:
            open_re = re.compile(
                r'<div\b[^>]*\bclass=(["\'])([^"\']*)\1[^>]*>',
                re.IGNORECASE,
            )
            start = pos = None
            for m in open_re.finditer(html):
                if class_name in m.group(2).split():
                    start, pos = m.start(), m.end()
                    break
            if start is None:
                return None
            assert pos is not None
            depth = 1
            token_re = re.compile(r"</?div\b[^>]*>", re.IGNORECASE)
            for tm in token_re.finditer(html, pos):
                tok = tm.group(0)
                if tok.startswith("</"):
                    depth -= 1
                    if depth == 0:
                        return html[start : tm.end()]
                elif not tok.rstrip().endswith("/>"):
                    depth += 1
            return None

        ann_block = class_block(pages["index.html"], "announce")
        cta_block = class_block(pages["index.html"], "nav-cta")
        assert ann_block is not None
        assert cta_block is not None
        ann_canon = self._normalize_chrome("index.html", ann_block)
        cta_canon = self._normalize_chrome("index.html", cta_block)
        self.assertIsNotNone(ann_canon)
        assert ann_canon is not None
        self.assertIsNotNone(cta_canon)
        assert cta_canon is not None
        self.assertIn("mini-btn", ann_canon)
        self.assertNotIn("mini-btn", cta_canon)
        self.assertIn("lang-switch", cta_canon)

        for rel, html in sorted(pages.items()):
            ann = class_block(html, "announce")
            cta = class_block(html, "nav-cta")
            self.assertIsNotNone(ann, f"{rel}: sem .announce")
            assert ann is not None
            self.assertIsNotNone(cta, f"{rel}: sem .nav-cta")
            assert cta is not None
            self.assertEqual(
                self._normalize_chrome(rel, ann),
                ann_canon,
                f"{rel}: .announce diverge do canônico",
            )
            self.assertEqual(
                self._normalize_chrome(rel, cta),
                cta_canon,
                f"{rel}: .nav-cta diverge do canônico",
            )
            header = re.search(
                r"<header\b.*?>(.*?)</header>", html, re.DOTALL | re.IGNORECASE
            )
            self.assertIsNotNone(header, f"{rel}: sem <header>")
            assert header is not None
            self.assertNotIn(
                "mini-btn",
                header.group(1),
                f"{rel}: Agendar vazou para o <header>",
            )

    def test_site_chrome_sync_check(self):
        """Wrapper must report clean — partials are the only chrome source of truth."""
        proc = subprocess.run(
            [sys.executable, os.path.join(ROOT, "scripts", "sync-site-chrome.py"), "--check"],
            cwd=ROOT,
            capture_output=True,
            text=True,
            check=False,
        )
        self.assertEqual(
            proc.returncode,
            0,
            f"site-chrome drift:\n{proc.stdout}\n{proc.stderr}",
        )

    def test_legal_section_btn_primary_keeps_readable_color(self):
        """`.legal a` must not paint `.btn-primary` gold-on-gold (specificity trap)."""
        css = _read(os.path.join(ROOT, "css", "style.css"))
        self.assertRegex(
            css,
            r"\.legal\s+a\s*\{[^}]*color:\s*var\(--color-accent\)",
            "expected .legal a accent link style (context for the override)",
        )
        self.assertRegex(
            css,
            r"\.legal\s+a\.btn-primary\s*\{[^}]*color:\s*var\(--color-primary\)",
            "missing .legal a.btn-primary override — CTA text becomes invisible",
        )
        # Pages that ship primary CTAs inside section.legal (regression inventory)
        pages = _html()
        for rel in (
            "casos/menores-lgpd-art-14.html",
            "inventario-dados-pessoais-lgpd.html",
            "descobrir-dados-pessoais.html",
            "data-discovery-contabilidade.html",
            "data-discovery-advocacia.html",
            "data-discovery-condominios.html",
            "verticais.html",
            "faq.html",
        ):
            txt = pages[rel]
            self.assertIn('class="legal"', txt, f"{rel}: expected section.legal")
            self.assertIn("btn-primary", txt, f"{rel}: expected btn-primary CTA")


class Security(unittest.TestCase):
    # Public, non-secret identifiers that are allowed to appear in source.
    PUBLIC_OK = ("51690011", "76d53fe2", "3065320542")
    SECRET_PATTERNS: ClassVar[list[str]] = [
        r"-----BEGIN [A-Z ]*PRIVATE KEY-----",
        r"\bAKIA[0-9A-Z]{16}\b",             # AWS access key id
        r"\bghp_[0-9A-Za-z]{30,}\b",         # GitHub PAT
        r"\bxox[baprs]-[0-9A-Za-z-]{10,}\b", # Slack token
        r"\bsk-[0-9A-Za-z]{20,}\b",          # generic secret key
    ]

    def _tracked_text_files(self):
        out = _git("ls-files")
        for rel in out.splitlines():
            if rel.split(".")[-1] in ("html", "js", "css", "json", "yml", "yaml", "txt", "md", "xml"):
                yield rel

    def test_no_committed_secrets(self):
        for rel in self._tracked_text_files():
            txt = _read(os.path.join(ROOT, rel))
            for pat in self.SECRET_PATTERNS:
                m = re.search(pat, txt)
                self.assertIsNone(m, f"possível segredo em {rel}: {pat}")

    def test_security_txt_rfc9116_paths_match(self):
        """RFC 9116: /.well-known/security.txt plus optional root copy for Pages."""
        root = _read(os.path.join(ROOT, "security.txt"))
        well = _read(os.path.join(ROOT, ".well-known", "security.txt"))
        self.assertEqual(root, well)
        self.assertRegex(root, r"(?m)^Contact:\s+mailto:security@databoar\.com\.br\s*$")
        self.assertRegex(root, r"(?m)^Expires:\s+\d{4}-\d{2}-\d{2}T")
        self.assertIn("Canonical: https://databoar.com.br/.well-known/security.txt", root)

    def test_external_links_have_noopener(self):
        for name, txt in _html(include_en=True).items():
            self.assertEqual(
                _blank_without_noopener(txt), [], f"{name}: target=_blank sem rel=noopener"
            )

    def test_no_dangerous_js_sinks(self):
        for js in glob.glob(os.path.join(ROOT, "js", "*.js")):
            txt = _read(js)
            for bad in ("eval(", "new Function(", "document.write(", ".innerHTML ="):
                self.assertNotIn(bad, txt, f"{os.path.basename(js)}: sink perigoso {bad}")


class SupplyChain(unittest.TestCase):
    # (2) hosts allowed to be contacted by the visitor's browser. Google Fonts is a
    # KNOWN, documented exception pending self-hosting (see ADR-0001 / backlog #C).
    ALLOWED_EXTERNAL_HOSTS: ClassVar[set[str]] = {"fonts.googleapis.com", "fonts.gstatic.com"}
    # (3) endpoints the form JS is allowed to POST to.
    ALLOWED_FORM_HOSTS: ClassVar[set[str]] = {"api.hsforms.com"}

    def test_1_actions_pinned_to_sha(self):
        for wf in glob.glob(os.path.join(ROOT, ".github", "workflows", "*.yml")):
            for line in _read(wf).splitlines():
                m = re.search(r"uses:\s*([^\s@]+)@([^\s#]+)", line)
                if not m:
                    continue
                ref = m.group(2)
                self.assertRegex(
                    ref, r"^[0-9a-f]{40}$",
                    f"{os.path.basename(wf)}: action {m.group(1)} não pinada em SHA (ref={ref})",
                )

    def test_2_external_resources_allowlisted(self):
        # LOADED resources only: src=, and <link rel=stylesheet|preconnect|… href=>.
        # Navigation (<a href=…>) and metadata (<link rel=canonical|alternate>) are out of scope —
        # the browser does not fetch those as third-party assets the way stylesheets/fonts are.
        _loaded_link_rels = (
            "stylesheet", "preconnect", "preload", "prefetch", "dns-prefetch",
            "icon", "apple-touch-icon", "mask-icon",
        )
        for name, txt in _html(include_en=True).items():
            loaded = re.findall(r'\bsrc="(https?://[^"]+)"', txt)
            for tag in re.findall(r"<link\b[^>]*>", txt, flags=re.IGNORECASE):
                href_m = re.search(r'\bhref="(https?://[^"]+)"', tag, flags=re.IGNORECASE)
                rel_m = re.search(r'\brel="([^"]+)"', tag, flags=re.IGNORECASE)
                if not href_m or not rel_m:
                    continue
                rels = {r.strip().lower() for r in rel_m.group(1).split()}
                if rels.isdisjoint(_loaded_link_rels):
                    continue  # e.g. rel=canonical — SEO metadata, not a loaded asset
                loaded.append(href_m.group(1))
            for url in loaded:
                host = re.sub(r"^https?://", "", url).split("/")[0].lower()
                self.assertIn(
                    host, self.ALLOWED_EXTERNAL_HOSTS,
                    f"{name}: recurso externo CARREGADO fora do allowlist: {host} ({url[:60]})",
                )

    def test_3_form_endpoint_allowlisted(self):
        forms = _read(os.path.join(ROOT, "js", "forms.js"))
        for url in re.findall(r"https?://([^/\"'\s]+)", forms):
            host = url.lower()
            # ignore fallback mailto/domain mentions; only real POST hosts matter
            if host.endswith("hsforms.com") or host in self.ALLOWED_FORM_HOSTS:
                continue
            # allow our own domain / docs references, but never a generic exfil endpoint
            self.assertTrue(
                host.endswith(("databoar.com.br", "hubspot.com")),
                f"forms.js contata host inesperado: {host}",
            )


class BestiaryCopy(unittest.TestCase):
    """Order of 2026-11-14: the beasts section says only what the repos' docs prove.

    The source repos are private: no link to them, no internal detail, nothing simulated
    presented as product, and no legal wording in this section.
    """

    SECTIONS: ClassVar[tuple[str, ...]] = ("bestiais", "beasts")
    FORBIDDEN: ClassVar[list[str]] = [
        r"github\.com/DataBoar/(faithful-ferret|sage-remora|stealthy-stoat|keen-platypus)",
        r"ttl[_-]seconds",
        r"\bL3\b",
        r"futurex",
        r"ADR-\d{4}",
        r"\b(LGPD|RGPD|GDPR|DPO|encarregad|titular)\w*",
        r"conclus(ão|ao)\s+jur(í|i)dica",
        r"legal\s+(conclusion|ruling)",
        r"CAVP[- ]validated\b",
        r"FIPS[- ]140",
    ]

    def _sections(self):
        txt = _read(os.path.join(ROOT, "opensource.html"))
        out = []
        for sid in self.SECTIONS:
            m = re.search(
                rf'<section class="diff-section" id="{sid}">(.*?)</section>', txt, re.DOTALL
            )
            self.assertIsNotNone(m, f"opensource.html: section #{sid} missing")
            assert m is not None
            out.append((sid, m.group(1)))
        return out

    def test_beasts_section_has_no_internal_or_legal_detail(self):
        for sid, body in self._sections():
            for pat in self.FORBIDDEN:
                m = re.search(pat, body, re.IGNORECASE)
                self.assertIsNone(m, f"#{sid}: forbidden /{pat}/ -> {m.group(0) if m else ''}")

    def test_beasts_section_labels_what_is_simulated(self):
        for sid, body in self._sections():
            low = body.lower()
            self.assertTrue(
                "simulad" in low or "simulated" in low, f"#{sid}: HSM must be labeled simulated"
            )
            self.assertTrue(
                "sint" in low or "synthetic" in low, f"#{sid}: demo data must be labeled synthetic"
            )
            self.assertTrue(
                "versão publicada" in low or "published release" in low,
                f"#{sid}: must say no release is published",
            )

    def test_pointers_from_home_and_solution_reach_the_section(self):
        for rel in ("index.html", "solucao.html"):
            txt = _read(os.path.join(ROOT, rel))
            self.assertIn('href="opensource.html#bestiais"', txt, rel)
            self.assertIn('href="opensource.html#beasts"', txt, rel)


_VOID = frozenset({"br", "img", "input", "meta", "link", "hr", "source", "col", "area",
                   "base", "embed", "track", "wbr"})
_SKIP = frozenset({"script", "style", "svg", "noscript", "head"})
_CHROME = frozenset({"header", "footer", "nav"})


class _PanelScan(HTMLParser):
    """Collects the PT/EN language panels of a page and the visible text outside them."""

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.stack = []     # (tag, lang, element id)
        self.records = []   # one dict per language panel, in document order
        self.loose = []     # visible content text that sits outside every panel
        self._open = []     # (stack depth, record) of the panels still open
        self._seq = 0

    def handle_starttag(self, tag, attrs):
        if tag in _VOID:
            return
        lang = dict(attrs).get("data-lang-panel")
        parent = self.stack[-1][2] if self.stack else 0
        self._seq += 1
        self.stack.append((tag, lang, self._seq))
        if lang:
            rec = {"lang": lang, "tag": tag, "parent": parent, "words": []}
            self.records.append(rec)
            self._open.append((len(self.stack), rec))

    def handle_endtag(self, tag):
        if tag in _VOID or tag not in [s[0] for s in self.stack]:
            return
        while self.stack:
            depth = len(self.stack)
            popped = self.stack.pop()
            if self._open and self._open[-1][0] == depth:
                self._open.pop()
            if popped[0] == tag:
                break

    def handle_data(self, data):
        words = data.split()
        if not words:
            return
        tags = [s[0] for s in self.stack]
        if any(tag in _SKIP for tag in tags):
            return
        if self._open:
            for _, rec in self._open:
                rec["words"].extend(words)
            return
        if any(tag in _CHROME for tag in tags):
            return
        if re.search(r"[^\W\d_]", data):  # ignore separators and punctuation
            self.loose.append(" ".join(words))


def _scan_panels(txt):
    scan = _PanelScan()
    scan.feed(txt)
    return scan


def _parity_problems(name, txt):
    """Every way a page can leave one language without its counterpart."""
    scan = _scan_panels(txt)
    problems = [
        f"{name}: texto de conteudo fora de painel de idioma: {text[:70]!r}"
        for text in scan.loose
    ]
    by_parent = {}
    for rec in scan.records:
        by_parent.setdefault(rec["parent"], []).append(rec)
    total_pt = total_en = 0
    for recs in by_parent.values():
        for i, rec in enumerate(recs):
            sample = " ".join(rec["words"][:6])
            if rec["lang"] not in ("pt-BR", "en"):
                problems.append(f"{name}: idioma de painel desconhecido {rec['lang']!r}")
            elif rec["lang"] == "pt-BR":
                twin = recs[i + 1] if i + 1 < len(recs) else None
                if twin is None or twin["lang"] != "en" or twin["tag"] != rec["tag"]:
                    problems.append(f"{name}: painel PT sem irmao EN logo apos: {sample!r}")
                    continue
                if not twin["words"]:
                    problems.append(f"{name}: painel EN vazio para o PT {sample!r}")
                    continue
                total_pt += len(rec["words"])
                total_en += len(twin["words"])
                if len(rec["words"]) >= 15:
                    ratio = len(twin["words"]) / len(rec["words"])
                    if not 0.6 <= ratio <= 1.5:
                        problems.append(
                            f"{name}: razao de palavras EN/PT {ratio:.2f} fora de 0,6-1,5: {sample!r}"
                        )
            elif i == 0 or recs[i - 1]["lang"] != "pt-BR":
                problems.append(f"{name}: painel EN sem PT antes: {sample!r}")
    if total_pt and not 0.6 <= total_en / total_pt <= 1.5:
        problems.append(f"{name}: razao de palavras da pagina {total_en / total_pt:.2f} fora de 0,6-1,5")
    return problems


class BilingualParity(unittest.TestCase):
    """Every PT content block has a non-empty EN twin (text, not only nav). Faithful
    translation is a human review; this gate only blocks a page that leaves a language out."""

    def test_every_page_has_en_for_every_pt_block(self):
        problems = []
        for name, txt in _html().items():
            problems.extend(_parity_problems(name, txt))
        self.assertEqual(problems, [], "\n" + "\n".join(problems))

    def test_scanner_catches_a_missing_translation(self):
        base = '<body><div data-lang-panel="pt-BR"><p>{}</p></div>{}</body>'
        long_pt = " ".join(["palavra"] * 20)
        long_en = " ".join(["word"] * 20)
        ok = base.format(long_pt, f'<div data-lang-panel="en" hidden><p>{long_en}</p></div>')
        self.assertEqual(_parity_problems("ok.html", ok), [])
        no_twin = base.format(long_pt, "")
        self.assertTrue(any("sem irmao EN" in p for p in _parity_problems("a.html", no_twin)))
        empty = base.format(long_pt, '<div data-lang-panel="en" hidden></div>')
        self.assertTrue(any("EN vazio" in p for p in _parity_problems("b.html", empty)))
        short = base.format(long_pt, '<div data-lang-panel="en" hidden><p>word</p></div>')
        self.assertTrue(any("razao" in p for p in _parity_problems("c.html", short)))
        loose = ok.replace("<body>", "<body><p>Texto solto em portugues</p>")
        self.assertTrue(any("fora de painel" in p for p in _parity_problems("d.html", loose)))


def _build_en():
    """The generator module (scripts/build-en.py), loaded by path."""
    import importlib.util

    spec = importlib.util.spec_from_file_location(
        "build_en", os.path.join(ROOT, "scripts", "build-en.py")
    )
    assert spec is not None
    mod = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(mod)
    return mod


class _Extract(HTMLParser):
    """Reads a page with a real HTML parser, never with a regex over tags.

    Regexes that "filter" HTML (``<script.*?</script>``) miss ``<SCRIPT>``, ``</script >``
    and friends — CodeQL py/bad-tag-filter. The parser knows them all.
    ``rest`` is the page without script/style elements; ``scripts`` holds (type, body).
    """

    def __init__(self):
        super().__init__(convert_charrefs=False)
        self.rest = []
        self.scripts = []
        self.tags = []  # (tag, {attr: value}) of every start tag, scripts included
        self.lines = []  # line number of each entry of ``tags``
        self._open = None

    def handle_starttag(self, tag, attrs):
        attr = {k.lower(): (v or "") for k, v in attrs}
        self.tags.append((tag, attr))
        self.lines.append(self.getpos()[0])
        if tag in ("script", "style"):
            self._open = (tag, attr.get("type", "").lower(), [])
        else:
            self.rest.append(self.get_starttag_text())

    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs)

    def handle_endtag(self, tag):
        if self._open and tag == self._open[0]:
            self.scripts.append((self._open[0], self._open[1], "".join(self._open[2])))
            self._open = None
        else:
            self.rest.append(f"</{tag}>")

    def handle_data(self, data):
        (self._open[2] if self._open else self.rest).append(data)

    def handle_entityref(self, name):
        self.rest.append(f"&{name};")

    def handle_charref(self, name):
        self.rest.append(f"&#{name};")

    def handle_comment(self, data):
        self.rest.append(f"<!--{data}-->")


def _extract(txt):
    parser = _Extract()
    parser.feed(txt)
    parser.close()
    return parser


def _ids(txt):
    return {a[k] for _t, a in _extract(txt).tags for k in ("id", "name") if a.get(k)}


def _links(txt):
    return [a[k] for _t, a in _extract(txt).tags for k in ("href", "src") if k in a]


def _ld_blocks(txt):
    import json

    return [json.loads(body) for _t, kind, body in _extract(txt).scripts if kind == "application/ld+json" and body is not None]


def _blank_without_noopener(txt):
    """href of every target=_blank anchor that lacks rel=noopener (any case, any quoting)."""
    return [
        attr.get("href", "")
        for tag, attr in _extract(txt).tags
        if tag == "a"
        and attr.get("target", "").lower() == "_blank"
        and "noopener" not in attr.get("rel", "").lower().split()
    ]


def _shape(obj, key=""):
    """Structure of a JSON-LD value: keys, list lengths, @type/position kept, text erased."""
    if isinstance(obj, dict):
        return {k: _shape(v, k) for k, v in obj.items() if k not in ("inLanguage", "dateModified")}
    if isinstance(obj, list):
        return [_shape(v, key) for v in obj]
    return obj if key in ("@context", "@type", "position") else "text"


def _broken_links(rel, txt):
    """Local links of a page (path relative to the repo root) whose file or anchor does not exist."""
    doc = _extract(txt)
    base = os.path.dirname(os.path.join(ROOT, rel))
    problems = []
    for (_tag, attr), line in zip(doc.tags, doc.lines, strict=True):
        for link in (attr[k] for k in ("href", "src") if k in attr):
            if re.match(r"^(https?:|mailto:|tel:|//)", link):
                continue
            path, _, frag = link.partition("#")
            if not path:
                target = txt
            else:
                full = os.path.normpath(os.path.join(base, path))
                if os.path.isdir(full):
                    full = os.path.join(full, "index.html")
                if not os.path.exists(full):
                    problems.append(f"{rel}:{line}: link quebrado {link}")
                    continue
                target = _read(full) if full.endswith(".html") else ""
            if frag and target and frag not in _ids(target):
                problems.append(f"{rel}:{line}: âncora inexistente {link}")
    return problems


class EnglishSite(unittest.TestCase):
    """/en/ is generated (scripts/build-en.py) and committed; hreflang, JSON-LD and dates agree."""

    PAIRS: ClassVar[list[str]] = []
    SINGLE: ClassVar[set[str]] = {"login.html", "agende-demonstracao.html"}

    @classmethod
    def setUpClass(cls):
        cls.b = _build_en()
        cls.PAIRS = cls.b.pair_pages()
        cls.pt = {rel: _read(os.path.join(ROOT, rel)) for rel in cls.b.all_pages()}
        cls.en = {rel: _read(os.path.join(ROOT, "en", rel)) for rel in cls.PAIRS}

    def test_generator_check_is_clean(self):
        """The committed /en/, head blocks, stamps and sitemap are what the script writes."""
        if self.b.is_shallow():
            self.skipTest("shallow clone: the page dates come from the full git log")
        r = subprocess.run(
            [sys.executable, os.path.join(ROOT, "scripts", "build-en.py"), "--check"],
            capture_output=True, text=True, check=False,
        )
        self.assertEqual(r.returncode, 0, f"drift em /en/ — rode scripts/build-en.py:\n{r.stdout}{r.stderr}")

    def test_parser_rebuild_is_lossless(self):
        """The generator rewrites pages with an HTML parser: with no rule applied it must change nothing."""
        for rel, txt in self.pt.items():
            self.assertEqual(self.b.rebuild(txt, None, set()), txt, f"{rel}: rebuild altera o HTML")

    def test_en_pages_match_the_pairs_exactly(self):
        found = {os.path.relpath(p, os.path.join(ROOT, "en")).replace("\\", "/") for p in EN_FILES}
        self.assertEqual(found, set(self.PAIRS))
        for rel in self.SINGLE:
            self.assertNotIn(rel, found, f"{rel} é URL única e não tem par em /en/")

    def test_en_pages_are_only_english(self):
        accent = re.compile(r"[ãõçáéíóúâêôà]", re.IGNORECASE)
        for rel, txt in self.en.items():
            self.assertIn('<html lang="en">', txt, rel)
            self.assertNotIn('data-lang-panel="pt-BR"', txt, f"en/{rel}: painel PT sobrou")
            self.assertNotRegex(txt, r"<[^<>]*\shidden(?=[\s>/])", f"en/{rel}: elemento oculto sobrou")
            self.assertEqual([t for t, _a in _extract(txt).tags].count("h1"), 1, f"en/{rel}: um h1 só")
            body = "".join(_extract(txt).rest)
            for line in body.splitlines():
                if "Português (Brasil)" in line:  # the PT name of the language, in the selector
                    continue
                self.assertIsNone(accent.search(line), f"en/{rel}: texto em PT: {line.strip()[:100]}")

    def test_every_page_has_one_main_and_articles_where_expected(self):
        for rel, txt in self.pt.items():
            self.assertEqual([t for t, _a in _extract(txt).tags].count("main"), 1, f"{rel}: um <main> só")
            self.assertLess(txt.index("</header>"), txt.index("<main"), rel)
            self.assertLess(txt.index("</main>"), txt.index("<footer"), rel)
        for rel in self.PAIRS:
            if 'property="og:type" content="article"' in self.pt[rel]:
                self.assertIn("<article", self.pt[rel], f"{rel}: página de artigo sem <article>")
                self.assertIn("<article", self.en[rel], f"en/{rel}: página de artigo sem <article>")

    def test_hreflang_is_complete_and_reciprocal(self):
        alt = re.compile(r'<link rel="alternate" hreflang="([^"]+)" href="([^"]+)">')
        for rel in self.PAIRS:
            want = {
                "pt-BR": self.b.url(rel, "pt"),
                "en": self.b.url(rel, "en"),
                "x-default": self.b.url(rel, "pt"),
            }
            for label, txt, own in (("", self.pt[rel], "pt"), ("en/", self.en[rel], "en")):
                self.assertEqual(dict(alt.findall(txt)), want, f"{label}{rel}: hreflang")
                canon = re.findall(r'<link rel="canonical" href="([^"]+)">', txt)
                self.assertEqual(canon, [self.b.url(rel, own)], f"{label}{rel}: canonical próprio")
                if 'property="og:url"' in txt:
                    self.assertIn(f'property="og:url" content="{self.b.url(rel, own)}"', txt)
                    loc = "pt_BR" if own == "pt" else "en_US"
                    self.assertIn(f'property="og:locale" content="{loc}"', txt, f"{label}{rel}")
        for rel in self.SINGLE:
            self.assertNotIn("hreflang", self.pt[rel], f"{rel}: URL única fica fora do hreflang")

    def test_sitemap_lists_both_languages_with_alternates_and_real_dates(self):
        import xml.etree.ElementTree as ET

        ns = {"s": "http://www.sitemaps.org/schemas/sitemap/0.9", "x": "http://www.w3.org/1999/xhtml"}
        root = ET.parse(os.path.join(ROOT, "sitemap.xml")).getroot()
        entries = {}
        for u in root.findall("s:url", ns):
            loc_elem = u.find("s:loc", ns)
            lastmod_elem = u.find("s:lastmod", ns)
            assert loc_elem is not None and loc_elem.text is not None
            assert lastmod_elem is not None
            loc = loc_elem.text
            entries[loc] = (
                lastmod_elem.text,
                {a.get("hreflang"): a.get("href") for a in u.findall("x:link", ns)},
            )
        for rel in self.PAIRS:
            want = {
                "pt-BR": self.b.url(rel, "pt"),
                "en": self.b.url(rel, "en"),
                "x-default": self.b.url(rel, "pt"),
            }
            day = re.search(r'<time datetime="([^"]+)"', self.pt.get(rel, "") if rel != "index.html" else "")
            for lang in ("pt", "en"):
                loc = self.b.url(rel, lang)
                self.assertIn(loc, entries, f"sitemap sem {loc}")
                self.assertEqual(entries[loc][1], want, f"sitemap: alternates de {loc}")
                if day:
                    lastmod = entries[loc][0]
                    assert lastmod is not None
                    self.assertEqual(lastmod, day.group(1), f"sitemap: lastmod de {loc}")
        locs = set(entries)
        self.assertNotIn(f"{self.b.BASE}/login.html", locs)
        self.assertNotIn(f"{self.b.BASE}/en/agende-demonstracao.html", locs)
        for loc in locs:  # nothing in the sitemap points to a file that does not exist
            path = loc.replace(self.b.BASE + "/", "") or "index.html"
            path = (path + "index.html") if path.endswith("/") else path
            self.assertTrue(os.path.exists(os.path.join(ROOT, path)), f"sitemap: {loc} não existe")

    def test_jsonld_has_the_same_shape_in_both_languages_and_the_same_date(self):
        for rel in self.PAIRS:
            pt, en = _ld_blocks(self.pt[rel]), _ld_blocks(self.en[rel])
            self.assertEqual(len(pt), len(en), f"{rel}: nº de blocos JSON-LD")
            for a, b in zip(pt, en, strict=True):
                self.assertEqual(_shape(a), _shape(b), f"{rel}: estrutura do JSON-LD")
                self.assertEqual(a["inLanguage"], "pt-BR", rel)
                self.assertEqual(b["inLanguage"], "en", f"en/{rel}")
                self.assertRegex(a["dateModified"], r"^\d{4}-\d{2}-\d{2}$")
                self.assertEqual(a["dateModified"], b["dateModified"], rel)
                if rel != "index.html":
                    self.assertIn(f'datetime="{a["dateModified"]}"', self.pt[rel], f"{rel}: data visível")
                    self.assertIn(f'datetime="{a["dateModified"]}"', self.en[rel], f"en/{rel}: data visível")

    def test_page_dates_are_not_in_the_future(self):
        today = __import__("datetime").date.today().isoformat()
        for rel in self.PAIRS:
            for m in re.findall(r'<time datetime="([^"]+)"', self.pt[rel]):
                self.assertLessEqual(m, today, f"{rel}: data no futuro")

    def test_en_links_resolve_to_files_and_anchors(self):
        for rel, txt in self.en.items():
            self.assertEqual(_broken_links(f"en/{rel}", txt), [])

    def test_en_pages_link_single_url_pages_at_the_root(self):
        for rel, txt in self.en.items():
            for single in self.SINGLE:
                for link in _links(txt):
                    if link.endswith(single):
                        self.assertNotIn("en/", link)
                        self.assertTrue(link.startswith("../"), f"en/{rel}: {link} deve apontar para a raiz")

    def test_language_switch_navigates_and_never_redirects_by_browser(self):
        js = _read(os.path.join(ROOT, "js", "site.js"))
        self.assertNotRegex(js, r"navigator\.(languages?|userLanguage)", "sem detecção de idioma pelo navegador")
        self.assertNotRegex(js, r"location\.(replace|assign)\(", "sem redirect automático")
        self.assertIn('rel="alternate"][hreflang=', js, "o seletor navega pelo hreflang da página")

    def test_hreflang_pairs_have_no_orphan_en_files(self):
        self.assertEqual(self.b.pair_pages(), self.PAIRS)
        self.assertFalse(
            [p for p in EN_FILES if os.path.relpath(p, os.path.join(ROOT, "en")).replace("\\", "/") not in self.PAIRS]
        )


def _sitemap_locs(xml):
    """Every <loc> of the sitemap, in order, repetitions kept. Malformed XML raises ParseError."""
    import io
    import xml.etree.ElementTree as ET

    tag = "{http://www.sitemaps.org/schemas/sitemap/0.9}loc"
    return [(el.text or "").strip() for el in ET.parse(io.StringIO(xml)).getroot().iter(tag)]


def _robots_problems(robots, locs, base):
    """robots.txt keeps the public crawl policy: every sitemap URL open, sitemap declared.

    A Disallow is read as a path prefix for any robot; an Allow that reopens part of it is ignored.
    """
    problems = []
    if not re.search(r"(?im)^user-agent:[ \t]*\*[ \t]*$", robots):
        problems.append("robots.txt: falta a política geral (User-agent: *)")
    if re.findall(r"(?im)^sitemap:[ \t]*(\S+)", robots) != [f"{base}/sitemap.xml"]:
        problems.append(f"robots.txt: falta a linha única Sitemap: {base}/sitemap.xml")
    for n, line in enumerate(robots.splitlines(), 1):
        rule = re.match(r"(?i)disallow:[ \t]*([^\s#*$]+)", line.strip())
        if rule:
            problems += [
                f"robots.txt:{n}: bloqueia {loc}, que está no sitemap"
                for loc in locs
                if loc.removeprefix(base).startswith(rule.group(1))
            ]
    return problems


def _page_of(loc, base):
    """Path (relative to the repo root) of the page a sitemap URL points to."""
    path = loc.removeprefix(base + "/")
    return path + "index.html" if not path or path.endswith("/") else path


def _linked_pages(pages):
    """Pages that receive a local link from another page."""
    linked = set()
    for rel, txt in pages.items():
        for link in _links(txt):
            path = link.partition("#")[0]
            if not path or re.match(r"^(https?:|mailto:|tel:|//)", link):
                continue
            target = os.path.normpath(os.path.join(os.path.dirname(rel), path)).replace("\\", "/")
            if not os.path.splitext(target)[1]:  # a directory: "./", "../", "en/"
                target = os.path.normpath(os.path.join(target, "index.html")).replace("\\", "/")
            if target != rel:
                linked.add(target)
    return linked


def _h1_count(rel, txt, b):
    """Number of <h1> a reader sees, per language (a source page has the two languages in panels)."""
    views = {"en": txt}
    if not rel.startswith("en/"):
        swapped = (
            txt.replace('data-lang-panel="en"', 'data-lang-panel="_"')
            .replace('data-lang-panel="pt-BR"', 'data-lang-panel="en"')
            .replace('data-lang-panel="_"', 'data-lang-panel="pt-BR"')
        )
        # rebuild() drops the "pt-BR" panels, so the swapped text gives the PT view
        views = {"pt-BR": b.rebuild(swapped, rel, set()), "en": b.rebuild(txt, rel, set())}
    return {lang: [t for t, _a in _extract(view).tags].count("h1") for lang, view in views.items()}


def _seo_problems(pages, locs, b):
    """SEO invariants of the pages listed in the sitemap (``b`` is the build-en module)."""
    problems = [f"sitemap.xml: URL repetida {loc}" for loc in sorted({x for x in locs if locs.count(x) > 1})]
    linked = _linked_pages(pages)
    seen = {}  # (language, field, text) -> first page that uses it
    for loc in dict.fromkeys(locs):
        rel = _page_of(loc, b.BASE)
        if rel not in pages:
            problems.append(f"sitemap.xml: {loc} não é página do site")
            continue
        doc = _extract(pages[rel])
        metas = [
            (line, attr.get("name", "").lower(), attr.get("content", ""))
            for (tag, attr), line in zip(doc.tags, doc.lines, strict=True)
            if tag == "meta"
        ]
        head = "".join(doc.rest).partition("</head>")[0]
        fields = {
            "<title>": re.findall(r"<title>(.*?)</title>", head, re.DOTALL | re.IGNORECASE),
            "meta description": [content for _line, name, content in metas if name == "description"],
        }
        for field, values in fields.items():
            if len(values) != 1 or not values[0].strip():
                problems.append(f"{rel}: {field}: esperado um, não vazio; achei {values}")
                continue
            lang = "en" if rel.startswith("en/") else "pt-BR"
            first = seen.setdefault((lang, field, values[0].strip()), rel)
            if first != rel:
                problems.append(f"{rel}: {field} igual ao de {first}")
        canonical = [
            attr.get("href") for tag, attr in doc.tags
            if tag == "link" and attr.get("rel", "").lower() == "canonical"
        ]
        if canonical != [loc]:
            problems.append(f"{rel}: canonical: esperado {loc}; achei {canonical}")
        problems += [
            f"{rel}:{line}: noindex em página do sitemap"
            for line, name, content in metas
            if name in ("robots", "googlebot") and re.search(r"\b(noindex|none)\b", content, re.IGNORECASE)
        ]
        problems += [
            f"{rel}: h1 ({lang}): esperado 1, achei {count}"
            for lang, count in _h1_count(rel, pages[rel], b).items()
            if count != 1
        ]
        if rel not in linked:
            problems.append(f"{rel}: página órfã, nenhuma outra página tem link para ela")
    return problems


def _ld_problems(rel, txt, base):
    """JSON-LD parses; Organization and SoftwareApplication have a name and a URL of this site."""
    try:
        blocks = _ld_blocks(txt)
    except ValueError as exc:
        return [f"{rel}: JSON-LD inválido: {exc}"]
    problems = []
    for block in blocks:
        kind = block.get("@type")
        if block.get("@context") != "https://schema.org" or not kind:
            problems.append(f"{rel}: JSON-LD sem @context/@type do schema.org")
        elif kind in ("Organization", "SoftwareApplication"):
            if not block.get("name"):
                problems.append(f"{rel}: {kind} sem name")
            if not str(block.get("url", "")).startswith(f"{base}/"):
                problems.append(f"{rel}: {kind} com url fora de {base}")
    return problems


class SeoChecks(unittest.TestCase):
    """Issue #164: deterministic, offline SEO invariants. What is indexable is what the sitemap lists.

    Canonical/hreflang pairs, sitemap alternates and dates, and the JSON-LD shape are checked by
    EnglishSite; here are the gaps, plus the proof that those EnglishSite checks do fail.
    """

    @classmethod
    def setUpClass(cls):
        cls.b = _build_en()
        cls.pages = _html(include_en=True)
        cls.locs = _sitemap_locs(_read(os.path.join(ROOT, "sitemap.xml")))

    # ── the real site ──

    def test_D9_3_1_pages_in_the_sitemap(self):
        problems = _seo_problems(self.pages, self.locs, self.b)
        self.assertEqual(problems, [], "\n" + "\n".join(problems))

    def test_D9_3_2_robots(self):
        robots = _read(os.path.join(ROOT, "robots.txt"))
        self.assertEqual(_robots_problems(robots, self.locs, self.b.BASE), [])

    def test_D9_3_3_jsonld(self):
        for rel, txt in self.pages.items():
            self.assertEqual(_ld_problems(rel, txt, self.b.BASE), [])

    def test_D9_3_4_links_of_the_source_pages(self):
        for rel, txt in _html().items():  # the EN pages: EnglishSite
            self.assertEqual(_broken_links(rel, txt), [])

    # ── a small valid site and what must fail in it ──

    def _mini_site(self):
        """PT/EN pair + single-URL page in the sitemap + login.html, legitimately out of it."""
        page = (
            '<html><head>\n<title>{t}</title>\n<meta name="description" content="{d}">\n'
            '<link rel="canonical" href="{c}">\n</head><body>\n{body}\n</body></html>\n'
        )
        both = '<h1 data-lang-panel="pt-BR">Um</h1><h1 data-lang-panel="en" hidden>One</h1>'
        base = self.b.BASE
        pages = {
            "index.html": page.format(
                t="Casa", d="Descrição", c=f"{base}/", body=both + '<a href="demo.html#x">d</a>'),
            "demo.html": page.format(
                t="Demo", d="Agende", c=f"{base}/demo.html", body=both + '<a href="./">i</a><a href="en/">e</a>'),
            "en/index.html": page.format(t="Casa", d="Descrição", c=f"{base}/en/", body="<h1>One</h1>"),
            "login.html": "<html><head><title>Login</title></head><body></body></html>",
        }
        return pages, [f"{base}/", f"{base}/en/", f"{base}/demo.html"]

    def test_D9_3_5_valid_site_passes(self):
        """The same title in the PT and EN twins is valid, and login.html is not checked."""
        pages, locs = self._mini_site()
        self.assertEqual(_seo_problems(pages, locs, self.b), [])

    def test_D9_3_6_page_problems_are_reported(self):
        cases = {
            "title vazio": ("<title>Demo</title>", "<title> </title>", "demo.html: <title>"),
            "sem title": ("<title>Demo</title>", "", "demo.html: <title>"),
            "title repetido": ("<title>Demo</title>", "<title>Casa</title>", "igual ao de index.html"),
            "description vazia": ('content="Agende"', 'content=""', "demo.html: meta description"),
            "sem description": ('name="description"', 'name="x"', "demo.html: meta description"),
            "description repetida": ('content="Agende"', 'content="Descrição"', "igual ao de index.html"),
            "sem canonical": ('rel="canonical"', 'rel="x"', "demo.html: canonical"),
            "canonical de outro site": (
                "https://databoar.com.br/demo.html", "https://example.org/x", "demo.html: canonical"),
            "noindex": (
                "<title>", '<meta name="ROBOTS" content="NoIndex, follow">\n<title>', "demo.html:2: noindex"),
            "sem h1 em EN": ('<h1 data-lang-panel="en" hidden>One</h1>', "", "demo.html: h1 (en)"),
            "dois h1 em PT": ("</body>", '<h1 data-lang-panel="pt-BR">x</h1></body>', "demo.html: h1 (pt-BR)"),
        }
        for label, (old, new, want) in cases.items():
            with self.subTest(label):
                pages, locs = self._mini_site()
                self.assertIn(old, pages["demo.html"])
                pages["demo.html"] = pages["demo.html"].replace(old, new, 1)
                self.assertIn(want, "\n".join(_seo_problems(pages, locs, self.b)))

    def test_D9_3_7_sitemap_problems_are_reported(self):
        import xml.etree.ElementTree as ET

        pages, locs = self._mini_site()
        base = self.b.BASE
        self.assertIn("URL repetida", "\n".join(_seo_problems(pages, [*locs, locs[0]], self.b)))
        self.assertIn("não é página", "\n".join(_seo_problems(pages, [*locs, f"{base}/nada.html"], self.b)))
        pages["index.html"] = pages["index.html"].replace('href="demo.html#x"', 'href="#"')
        self.assertIn("demo.html: página órfã", "\n".join(_seo_problems(pages, locs, self.b)))
        xml = _read(os.path.join(ROOT, "sitemap.xml"))
        with self.assertRaises(ET.ParseError):
            _sitemap_locs(xml.replace("</urlset>", ""))

    def test_D9_3_8_robots_problems_are_reported(self):
        _pages, locs = self._mini_site()
        base = self.b.BASE
        ok = f"User-agent: *\nAllow: /\nDisallow: /admin/\n\nSitemap: {base}/sitemap.xml\n"
        self.assertEqual(_robots_problems(ok, locs, base), [])
        cases = {
            "site inteiro": (ok.replace("/admin/", "/"), "robots.txt:3: bloqueia"),
            "pagina do sitemap": (ok.replace("/admin/", "/demo"), "robots.txt:3: bloqueia"),
            "so um robo": (ok + "User-agent: GPTBot\nDisallow: /\n", "robots.txt:7: bloqueia"),
            "sem sitemap": (ok.replace("Sitemap:", "#"), "Sitemap"),
            "sem politica geral": (ok.replace("User-agent: *", "User-agent: X"), "User-agent: *"),
        }
        for label, (robots, want) in cases.items():
            with self.subTest(label):
                self.assertIn(want, "\n".join(_robots_problems(robots, locs, base)))

    def test_D9_3_9_jsonld_problems_are_reported(self):
        base = self.b.BASE
        page = '<script type="application/ld+json">{}</script>'
        ok = f'{{"@context": "https://schema.org", "@type": "Organization", "name": "N", "url": "{base}/"}}'
        self.assertEqual(_ld_problems("a.html", page.format(ok), base), [])
        cases = {
            "json invalido": (ok[:-1], "JSON-LD inválido"),
            "sem @type": (ok.replace("@type", "x"), "sem @context/@type"),
            "contexto errado": (ok.replace("schema.org", "example.org"), "sem @context/@type"),
            "sem nome": (ok.replace('"name"', '"x"'), "Organization sem name"),
            "url de outro site": (ok.replace(f"{base}/", "https://example.org/"), "Organization com url fora"),
        }
        for label, (block, want) in cases.items():
            with self.subTest(label):
                self.assertIn(want, "\n".join(_ld_problems("a.html", page.format(block), base)))

    def test_D9_3_10_broken_links_are_reported(self):
        page = '<p>x</p>\n<a href="nada.html">a</a><a href="faq.html#nada">b</a><img src="images/nada.png">'
        self.assertEqual(
            _broken_links("teste.html", page),
            [
                "teste.html:2: link quebrado nada.html",
                "teste.html:2: âncora inexistente faq.html#nada",
                "teste.html:2: link quebrado images/nada.png",
            ],
        )
        good = '<a href="./">a</a><a href="casos/">b</a>'.replace("casos/", "en/casos/menores-lgpd-art-14.html")
        self.assertEqual(_broken_links("teste.html", good + '<a href="https://example.org/">c</a>'), [])

    def test_D9_3_11_english_site_checks_do_fail(self):
        """Negative proof of the checks that already existed: canonical, hreflang and JSON-LD dates."""
        EnglishSite.setUpClass()
        rel = "solucao.html"
        url = f"{self.b.BASE}/en/{rel}"
        cases = (
            ("test_hreflang_is_complete_and_reciprocal", "en", rel,
             f'rel="canonical" href="{url}"', f'rel="canonical" href="{self.b.BASE}/{rel}"', "canonical próprio"),
            ("test_hreflang_is_complete_and_reciprocal", "pt", rel,
             f'hreflang="en" href="{url}"', f'hreflang="en" href="{self.b.BASE}/en/faq.html"', "hreflang"),
            ("test_jsonld_has_the_same_shape_in_both_languages_and_the_same_date", "en", "faq.html",
             '"dateModified": "20', '"dateModified": "19', "faq.html"),
        )
        for method, lang, page, old, new, want in cases:
            with self.subTest(method=method, lang=lang):
                case = EnglishSite(method)
                texts = dict(getattr(EnglishSite, lang))
                self.assertIn(old, texts[page])
                texts[page] = texts[page].replace(old, new, 1)
                setattr(case, lang, texts)
                with self.assertRaisesRegex(AssertionError, want):
                    getattr(case, method)()


class HtmlParsingGuard(unittest.TestCase):
    """The guardrails read HTML with a parser; these pages are the ones a regex gets wrong."""

    def test_script_and_style_variants_are_not_page_content(self):
        page = (
            '<p>ok</p><SCRIPT>var a = "<a href=no>";</SCRIPT ><script type="application/LD+JSON">'
            '{"a": 1}</script ><Style>a{}</STYLE><!-- <script>x</script> -->'
            '<A HREF="yes.html" TARGET="_blank" REL="noopener">x</A>'
        )
        got = _extract(page)
        self.assertEqual(_links(page), ["yes.html"])
        self.assertEqual([k for _t, k, _b in got.scripts], ["", "application/ld+json", ""])
        self.assertEqual(_ld_blocks(page), [{"a": 1}])
        self.assertNotIn("var a", "".join(got.rest))

    def test_noopener_check_sees_uppercase_and_single_quoted_anchors(self):
        bad = "<A TARGET='_blank' HREF='https://x.example'>x</A>"
        good = '<a target="_blank" href="https://x.example" rel="noopener noreferrer">x</a>'
        self.assertEqual(_blank_without_noopener(bad), ["https://x.example"])
        self.assertEqual(_blank_without_noopener(good), [])

    def test_no_regex_filters_script_or_style_tags_in_tests_and_scripts(self):
        """py/bad-tag-filter: no re.* over <script>/<style>; the parser does it."""
        bad = re.compile(r"re\.\w+\(.*<\(?(script|style)", re.IGNORECASE)
        for path in glob.glob(os.path.join(ROOT, "tests", "*.py")) + glob.glob(
            os.path.join(ROOT, "scripts", "*.py")
        ):
            for n, line in enumerate(_read(path).splitlines(), 1):
                if os.path.basename(path) == "test_guardrails.py" and "bad = re.compile" in line:
                    continue
                self.assertIsNone(bad.search(line), f"{os.path.basename(path)}:{n}: regex sobre <script>/<style>")


class AntiOverclaim(unittest.TestCase):
    FORBIDDEN: ClassVar[list[str]] = [
        r"garante[m]?\s+(a\s+)?conformidade",
        r"guarantees?\s+compliance",
        r"ensures?\s+compliance",
        r"\bcertifica(mos)?\b(?!\w)",
        r"\bcertifies\b",
        r"100%\s+de\s+(conformidade|precis|detec)",
        r"RIPD\s*\(Art\.?\s*30\)",          # the exact normative bug (RIPD is not LGPD Art.30)
        r"DPIA\s*\(Art\.?\s*30\)",          # DPIA is GDPR Art.35, not 30 (Art.30 = ROPA)
        r"byte\s+a\s+byte",                 # absolute reproducibility claim for ML/DL
        r"byte\s+for\s+byte",
        r"conclus(ão|ao)\s+jur(í|i)dica\b(?!.{0,40}n(ã|a)o)",  # must be "evidence, NOT legal conclusion"
    ]

    def test_no_forbidden_overclaims(self):
        for name, txt in _html(include_en=True).items():
            for pat in self.FORBIDDEN:
                m = re.search(pat, txt, re.IGNORECASE)
                self.assertIsNone(
                    m, f"{name}: overclaim proibido /{pat}/ -> {m.group(0) if m else ''}"
                )


class AntiLlmDecision(unittest.TestCase):
    # Only clearly AFFIRMATIVE "we use an LLM / generative model" claims are forbidden.
    # The site's correct posture ("nenhum LLM decide" / "sem LLM") must NOT be flagged.
    FORBIDDEN: ClassVar[list[str]] = [
        r"powered\s+by\s+(gpt|chatgpt|an?\s+llm|generative)",
        r"\b(gpt-4|gpt-5|chatgpt)\b",
        r"\bllm-powered\b",
    ]

    def test_no_llm_decides_findings(self):
        for name, txt in _html(include_en=True).items():
            for pat in self.FORBIDDEN:
                m = re.search(pat, txt, re.IGNORECASE)
                self.assertIsNone(m, f"{name}: claim de LLM-decisor /{pat}/")

    def test_no_llm_posture_present_somewhere(self):
        blob = " ".join(_html().values()).lower()
        self.assertTrue(
            ("sem llm" in blob) or ("no llm" in blob) or ("determin" in blob),
            "o site deve declarar a postura determinística / sem-LLM em algum lugar",
        )


class Hitl(unittest.TestCase):
    """The HITL is the sole author. No tool co-authorship / session trailers in commit messages."""

    FORBIDDEN_TRAILERS: ClassVar[list[str]] = [
        r"(?im)^\s*co-authored-by:\s*claude",
        r"(?im)^\s*co-authored-by:\s*(cursor|copilot|gpt|chatgpt|gemini|grok)",
        r"(?im)^\s*claude-session:",
        r"(?im)^\s*generated with \[?claude",
    ]

    def test_new_commits_have_no_tool_coauthorship(self):
        # Enforce going FORWARD from the guardrails baseline tag. Commits BEFORE the baseline
        # carry the 2026-08-05 incident trailers and are frozen (the branch ruleset blocks
        # history rewrite). Every commit AFTER the baseline MUST be clean.
        base = _git("rev-parse", "-q", "--verify", "refs/tags/guardrails-baseline^{commit}").strip()
        rng = f"{base}..HEAD" if base else "-1"
        log = _git("log", rng, "--format=%B%n==GRD==")
        for pat in self.FORBIDDEN_TRAILERS:
            m = re.search(pat, log)
            self.assertIsNone(
                m,
                f"commit novo com co-autoria/sessão de ferramenta proibida: {m.group(0) if m else ''}",
            )


class CategoryComparison(unittest.TestCase):
    """Issue #110 / deliverable 7.3: the category-comparison page compares by
    CATEGORY only — no vendor name, no 'alternative to X', no price, no
    superlative, and every third-party-category claim is dated and sourced.
    """

    PAGE = "comparacao.html"
    EN_PAGE = "en/comparacao.html"

    FORBIDDEN: ClassVar[list[str]] = [
        r"\bBigID\b",
        r"\bOneTrust\b",
        r"\bCollibra\b",
        r"\bThales\b",
        r"alternativas?\s+(open source\s+)?a",
        r"\bvs\.?\b",
        r"\bmelhor\b",
        r"\blíder\b",
        r"\bpreço\b",
        r"\bprice\b",
        r"\bnunca mais\b",
        # "não é conclusão jurídica" / "not a legal conclusion" são LIMITES honestos.
        # O guardrail anti-overclaim global do repo já cobre a forma afirmativa em
        # todas as páginas; duplicar aqui geraria falso-positivo na negação.
    ]

    def test_page_exists_pt_and_en(self):
        self.assertTrue(os.path.isfile(os.path.join(ROOT, self.PAGE)), "comparacao.html ausente")
        self.assertTrue(
            os.path.isfile(os.path.join(ROOT, self.EN_PAGE)), "en/comparacao.html ausente"
        )

    def test_no_vendor_names_prices_or_superlatives(self):
        for rel in (self.PAGE, self.EN_PAGE):
            txt = _read(os.path.join(ROOT, rel))
            for pat in self.FORBIDDEN:
                m = re.search(pat, txt, re.IGNORECASE)
                self.assertIsNone(
                    m, f"{rel}: overclaim proibido /{pat}/ -> {m.group(0) if m else ''}"
                )

    def test_four_categories_present(self):
        txt = _read(os.path.join(ROOT, self.PAGE))
        for cat in (
            "Registro declarativo",
            "Modelo oficial de registro",
            "DPO como serviço",
            "Descoberta técnica local",
        ):
            self.assertIn(cat, txt, f"categoria ausente em comparacao.html: {cat}")

    def test_claims_are_sourced_and_bounded(self):
        txt = _read(os.path.join(ROOT, self.PAGE))
        self.assertIn("LGPD", txt, "claim do ROPA sem fonte da LGPD art. 37")
        self.assertIn("art. 37", txt, "ROPA deve citar LGPD art. 37")
        self.assertIn("instrumento oficial", txt, "força do modelo oficial ausente")
        self.assertIn(
            "não transfere a responsabilidade",
            txt,
            "qualificador do DPO-as-a-service ausente",
        )
        self.assertTrue(
            "não conclusão jurídica" in txt.lower()
            or "não substitui análise jurídica" in txt.lower()
            or "não emite conclusões jurídicas" in txt.lower(),
            "limite do scanner ausente",
        )

    def test_pointers_from_faq_and_verticais(self):
        for rel in ("faq.html", "verticais.html"):
            txt = _read(os.path.join(ROOT, rel))
            self.assertIn(
                "comparacao.html", txt, f"{rel} deve apontar para a página de comparação"
            )


def _frontmatter(txt):
    """Top-level fields of a SKILL.md frontmatter: ({key: [value, indented lines...]}, problem).

    Strict on purpose (stdlib only, no YAML): between the two exact ``---`` lines there are only
    ``key: value`` lines and indented lines. Anything else, a blank line included, means the
    closing line is missing and the body is being read as frontmatter.
    """
    lines = txt.splitlines()
    if not lines or lines[0].rstrip() != "---":
        return {}, "frontmatter '---' inicial ausente"
    fields = {}
    key = None
    for n, line in enumerate(lines[1:], 2):
        if line.rstrip() == "---":
            return fields, None
        field = re.match(r"([A-Za-z_][\w-]*):(?:[ \t]+(.*))?$", line)
        if field:
            key = field.group(1)
            fields[key] = [(field.group(2) or "").strip()]
        elif key and line[:1] in (" ", "\t"):
            fields[key].append(line.strip())
        else:
            return {}, f"linha {n} não é do frontmatter; falta a linha de fechamento '---'?"
    return {}, "frontmatter não tem linha de fechamento '---'"


def _skill_problems(entry, txt):
    """Problems of a SKILL.md frontmatter (D8.6-1, D8.13); [] when it is valid."""
    fields, problem = _frontmatter(txt)
    if problem:
        return [f"skill {entry}: {problem}"]
    problems = [
        f"skill {entry}: campo {key!r} ausente no frontmatter"
        for key in ("name", "description")
        if key not in fields
    ]
    if problems:
        return problems
    name_val = fields["name"][0].strip('"').strip("'")
    if name_val != entry:
        problems.append(f"skill {entry}: name={name_val!r} != dir name")
    first, *rest = fields["description"]
    # a block scalar (> or |, with its indicators) has its text on the indented lines
    block = re.fullmatch(r"[>|][-+1-9]{0,2}(\s+#.*)?", first)
    desc_val = " ".join(rest) if block else first.strip('"').strip("'")
    if not desc_val.strip():
        problems.append(f"skill {entry}: description vazia")
    return problems


class AgentSkills(unittest.TestCase):
    """D8.6-1..D8.6-5: skill structure and operar-site content guards.

    Additive only — no existing checks change.
    """

    AGENTS_SKILLS_DIR = os.path.join(ROOT, ".agents", "skills")
    CLAUDE_SKILLS_DIR = os.path.join(ROOT, ".claude", "skills")
    SKILLS_LOCK = os.path.join(ROOT, "skills-lock.json")
    OPERAR_SITE = os.path.join(AGENTS_SKILLS_DIR, "operar-site", "SKILL.md")

    def test_D8_6_1_skill_frontmatter(self):
        """D8.6-1: each directory in .agents/skills has SKILL.md with name == dir and non-empty description."""
        if not os.path.isdir(self.AGENTS_SKILLS_DIR):
            self.fail(".agents/skills ausente")
        for entry in sorted(os.listdir(self.AGENTS_SKILLS_DIR)):
            skill_dir = os.path.join(self.AGENTS_SKILLS_DIR, entry)
            if not os.path.isdir(skill_dir):
                continue
            skill_md = os.path.join(skill_dir, "SKILL.md")
            self.assertTrue(
                os.path.isfile(skill_md), f"skill {entry}: SKILL.md ausente"
            )
            self.assertEqual(_skill_problems(entry, _read(skill_md)), [])

    def test_D8_13_rejects_broken_frontmatter(self):
        """D8.13-1..3: an empty block description and an unclosed frontmatter are caught."""
        cases = {
            "D8.13-1 bloco > vazio": ("---\nname: x\ndescription: >\n---\n\ncorpo\n", "description vazia"),
            "D8.13-1 bloco |- vazio": ("---\nname: x\ndescription: |-\nmetadata: y\n---\n", "description vazia"),
            "D8.13-1 bloco > so com espacos": ("---\nname: x\ndescription: >\n   \n---\n", "description vazia"),
            "D8.13-2 sem fechamento, regua no corpo": (
                "---\nname: x\ndescription: d\n\n# Titulo\n\ntexto\n\n---\n\nmais\n", "fechamento"),
            "D8.13-2 fechamento com quatro tracos": ("---\nname: x\ndescription: d\n----\ncorpo\n", "fechamento"),
            "D8.13-3 sem fechamento nenhum": ("---\nname: x\ndescription: d\n", "fechamento"),
            "D8.13-3 sem abertura": ("name: x\ndescription: d\n---\n", "inicial ausente"),
            "D8.13-3 description ausente": ("---\nname: x\n---\n", "'description' ausente"),
            "D8.13-3 description entre aspas vazia": ('---\nname: x\ndescription: ""\n---\n', "description vazia"),
            "D8.13-3 name de outra pasta": ("---\nname: y\ndescription: d\n---\n", "!= dir name"),
        }
        for label, (txt, want) in cases.items():
            with self.subTest(label):
                self.assertIn(want, " | ".join(_skill_problems("x", txt)))

    def test_D8_13_accepts_valid_frontmatter(self):
        """D8.13-4: the valid forms keep passing, a rule (---) in the body included."""
        cases = {
            "uma linha": "---\nname: x\ndescription: d\n---\n\ncorpo\n\n---\n\nmais\n",
            "aspas e metadata": '---\nname: "x"\ndescription: "d: e"\nmetadata:\n  version: 1.0.0\n---\n',
            "bloco > com texto": "---\nname: x\ndescription: >\n  linha um\n  linha dois\n---\n",
            "bloco |- com texto": "---\nname: x\ndescription: |-\n  linha um\n---\n",
        }
        for label, txt in cases.items():
            with self.subTest(label):
                self.assertEqual(_skill_problems("x", txt), [])

    def test_D8_6_2_claude_skills_symlinks(self):
        """D8.6-2: .claude/skills mirrors .agents/skills as symlinks to ../../.agents/skills/<name>."""
        if not os.path.isdir(self.AGENTS_SKILLS_DIR):
            self.fail(".agents/skills ausente")
        if not os.path.isdir(self.CLAUDE_SKILLS_DIR):
            self.fail(".claude/skills ausente")
        agent_names = {
            d
            for d in os.listdir(self.AGENTS_SKILLS_DIR)
            if os.path.isdir(os.path.join(self.AGENTS_SKILLS_DIR, d))
        }
        claude_entries = os.listdir(self.CLAUDE_SKILLS_DIR)
        self.assertEqual(
            set(claude_entries),
            agent_names,
            f".claude/skills entries {sorted(claude_entries)} != .agents/skills {sorted(agent_names)}",
        )
        for name in sorted(agent_names):
            link = os.path.join(self.CLAUDE_SKILLS_DIR, name)
            self.assertTrue(
                os.path.islink(link),
                f".claude/skills/{name}: não é symlink (pasta real ou arquivo); se estiver no Windows, verifique `git config core.symlinks true`",
            )
            target = os.readlink(link)
            expected = f"../../.agents/skills/{name}"
            self.assertEqual(
                target,
                expected,
                f".claude/skills/{name}: target={target!r} != esperado {expected!r}; se estiver no Windows, verifique `git config core.symlinks true`",
            )

    def test_D8_6_3_skills_lock_coverage(self):
        """D8.6-3: every skill in skills-lock.json has a directory in .agents/skills. Local skills (site-chrome, operar-site) are outside the lock."""
        import json
        self.assertTrue(
            os.path.isfile(self.SKILLS_LOCK), "skills-lock.json ausente"
        )
        with open(self.SKILLS_LOCK, encoding="utf-8") as fh:
            lock = json.load(fh)
        lock_skills = set(lock.get("skills", {}).keys())
        agent_names = {
            d
            for d in os.listdir(self.AGENTS_SKILLS_DIR)
            if os.path.isdir(os.path.join(self.AGENTS_SKILLS_DIR, d))
        }
        local_skills = {"site-chrome", "operar-site"}
        for skill in sorted(lock_skills):
            self.assertIn(
                skill,
                agent_names,
                f"skill do lock {skill!r} sem diretório em .agents/skills",
            )
        # skills in agent_names but not in lock must be a subset of the local ones
        # (operar-site may not exist yet in the test commit)
        extra = agent_names - lock_skills
        self.assertTrue(
            extra.issubset(local_skills),
            f"skills fora do lock {sorted(extra)} devem ser subconjunto de {sorted(local_skills)}",
        )
        # site-chrome must be present and outside the lock (local skill)
        self.assertIn("site-chrome", agent_names, "site-chrome ausente em .agents/skills")
        self.assertIn("site-chrome", extra, "site-chrome deve estar fora do lock (skill local)")
        # if operar-site exists, it must also be outside the lock (local skill)
        if "operar-site" in agent_names:
            self.assertIn("operar-site", extra, "operar-site deve estar fora do lock (skill local)")

    def test_D8_6_4_operar_site_content(self):
        """D8.6-4: operar-site/SKILL.md contains the mascot restriction phrase and key script/AGENTS.md references."""
        self.assertTrue(
            os.path.isfile(self.OPERAR_SITE), "operar-site/SKILL.md ausente"
        )
        txt = _read(self.OPERAR_SITE)
        # exact mascot restriction phrase
        self.assertIn(
            "The mascot stays: it is non-negotiable.",
            txt,
            "frase exata 'The mascot stays: it is non-negotiable.' ausente",
        )
        # required keywords
        for kw in (
            "hero",
            "scripts/build-en.py",
            "scripts/sync-site-chrome.py",
            "scripts/check-all.sh",
            "scripts/pre-commit",
            "AGENTS.md",
        ):
            self.assertIn(
                kw,
                txt,
                f"operar-site: palavra-chave obrigatória {kw!r} ausente",
            )

    def test_D8_6_5_operar_site_no_forbidden(self):
        """D8.6-5: operar-site/SKILL.md matches none of the four vendor-name patterns from
        CategoryComparison.FORBIDDEN (BigID, OneTrust, Collibra, Thales) nor any AntiOverclaim.FORBIDDEN.

        Selects the vendor patterns from CategoryComparison.FORBIDDEN without copying literals.
        Does NOT apply 'preço'/'price'/'vs'/'melhor'/'líder' because the skill must cite the prohibition.
        Keeps all AntiOverclaim.FORBIDDEN. Does NOT scan locked skills (pricing, competitors).
        """
        self.assertTrue(
            os.path.isfile(self.OPERAR_SITE), "operar-site/SKILL.md ausente"
        )
        txt = _read(self.OPERAR_SITE)
        # Select exactly the four vendor-name patterns from CategoryComparison.FORBIDDEN (first four)
        vendor_patterns = CategoryComparison.FORBIDDEN[:4]
        # Assert each selected pattern contains the expected vendor name
        expected_vendors = ("BigID", "OneTrust", "Collibra", "Thales")
        for pat, vendor in zip(vendor_patterns, expected_vendors):
            self.assertIn(
                vendor,
                pat,
                f"vendor pattern {pat!r} does not contain expected vendor {vendor!r}",
            )
        # Apply vendor patterns
        for pat in vendor_patterns:
            m = re.search(pat, txt, re.IGNORECASE)
            self.assertIsNone(
                m,
                f"operar-site: vendor pattern /{pat}/ casou -> {m.group(0) if m else ''}",
            )
        # Apply all AntiOverclaim.FORBIDDEN
        for pat in AntiOverclaim.FORBIDDEN:
            m = re.search(pat, txt, re.IGNORECASE)
            self.assertIsNone(
                m,
                f"operar-site: padrão proibido AntiOverclaim /{pat}/ casou -> {m.group(0) if m else ''}",
            )


if __name__ == "__main__":
    unittest.main(verbosity=2)
