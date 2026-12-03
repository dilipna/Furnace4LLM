"use client";

import Link from "next/link";
import { useState, useSyncExternalStore } from "react";
import { platformFor, type Installer } from "@/lib/download";
import "./site.css";

const subscribe = () => () => {};
const repo = "https://github.com/dilipna/Furnace4LLM";
export function ProductShell({ children }: { children: React.ReactNode }) {
  const [menuOpen, setMenuOpen] = useState(false);
  return <div className="download-site" data-theme="dark">
    <a className="product-skip" href="#product-main">Skip to content</a>
    <header className="product-header" onKeyDown={(event)=>{if(event.key === "Escape"){setMenuOpen(false);event.currentTarget.querySelector<HTMLButtonElement>(".menu-toggle")?.focus();}}}><Link prefetch={false} href="/" className="product-logo" aria-label="Furnace home"><span aria-hidden="true">F</span> Furnace</Link>
      <button className="menu-toggle" aria-expanded={menuOpen} aria-controls="product-navigation" onClick={()=>setMenuOpen(!menuOpen)}>{menuOpen ? "Close" : "Menu"}</button>
      <nav id="product-navigation" aria-label="Main navigation" data-open={menuOpen} onClick={()=>setMenuOpen(false)}><Link prefetch={false} href="/demo">What Is It</Link><Link prefetch={false} href="/support">Support</Link><Link prefetch={false} href="/pricing">Pricing</Link><Link prefetch={false} className="nav-try" href="/start">Try It</Link></nav>
    </header>
    <main id="product-main">{children}</main>
    <footer className="product-footer"><div><Link prefetch={false} href="/" className="product-logo"><span aria-hidden="true">F</span> Furnace</Link><p>Built for model researchers.</p></div><nav aria-label="Footer navigation"><Link prefetch={false} href="/docs">Docs</Link><Link prefetch={false} href="/security">Security</Link><Link prefetch={false} href="/privacy">Privacy</Link><Link prefetch={false} href="/terms">Terms</Link><a href={repo}>GitHub</a><Link prefetch={false} href="/earlier-work">Earlier work</Link></nav><small>Local Studio preview. Managed hosting is coming later.</small></footer>
  </div>;
}

export function DownloadButton({ installer }: { installer: Installer | null }) {
  const platform = useSyncExternalStore(subscribe, () => platformFor(navigator.userAgent), () => "windows" as const);
  const windows = platform === "windows";
  return <div className="download-block" id="download">
    {installer ? <a className="download-primary" href={windows ? (installer.download_url ?? "/downloads/" + installer.file) : "#platforms"} download={windows || undefined} onClick={windows ? undefined : () => document.getElementById("platforms")?.setAttribute("open", "")}>{windows ? "Download Furnace" : "See download options"}</a>
      : <Link prefetch={false} className="download-primary" href="/releases">Installer build status </Link>}
    <p className="download-caption">{installer ? `Windows x64 · ${installer.version} · ${(installer.bytes / 1048576).toFixed(1)} MiB · ${installer.signed ? "Signed" : "Unsigned preview"}` : "Windows installer preview · no public release yet"}</p>
    {installer && <details className="checksum"><summary>Version, build date & SHA-256</summary><dl><dt>Version</dt><dd>{installer.version}</dd>{installer.published_at && <><dt>Released (UTC)</dt><dd>{installer.published_at}</dd></>}<dt>Built (UTC)</dt><dd>{installer.built_at}</dd><dt>Source</dt><dd>{installer.commit}</dd><dt>SHA-256</dt><dd data-testid="checksum">{installer.sha256}</dd></dl><Link prefetch={false} href="/releases">How to verify this download</Link></details>}
    <details className="platform-options" id="platforms"><summary>Other platforms & requirements</summary>{installer && <p><a href={(installer.download_url ?? "/downloads/" + installer.file)} download>Download for Windows x64</a></p>}<p>Windows x64 is the installer target. Model runs have been recorded on Windows 11 with Docker Desktop. CPU works; NVIDIA is optional.</p><p>macOS and Linux: installer previews not built or verified. <a href={repo + "/blob/main/docs/operations/release-procedure.md"}>Source-based setup</a></p><p>No fixed universal RAM/disk promise: choose a recipe and review its memory, image and weight sizes. <Link prefetch={false} href="/start">See requirements.</Link></p></details>
  </div>;
}

export function DocPage({ title, eyebrow = "FURNACE GUIDE", children }: { title: string; eyebrow?: string; children: React.ReactNode }) {
  return <ProductShell><article className="product-doc"><p className="product-kicker">{eyebrow}</p><h1>{title}</h1>{children}</article></ProductShell>;
}
