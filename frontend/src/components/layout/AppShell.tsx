import { MoonStar, SunMedium } from "lucide-react";
import { useEffect, useState, type PropsWithChildren } from "react";
import { Sidebar } from "./Sidebar";

export function AppShell({ children }: PropsWithChildren) {
  const [theme, setTheme] = useState<"light" | "dark">("light");

  useEffect(() => {
    const savedTheme = window.localStorage.getItem("agent-interview-lab-theme");
    if (savedTheme === "light" || savedTheme === "dark") {
      setTheme(savedTheme);
      document.documentElement.classList.toggle("theme-dark", savedTheme === "dark");
      return;
    }

    const preferredDark = window.matchMedia("(prefers-color-scheme: dark)").matches;
    const nextTheme = preferredDark ? "dark" : "light";
    setTheme(nextTheme);
    document.documentElement.classList.toggle("theme-dark", preferredDark);
  }, []);

  function toggleTheme() {
    const nextTheme = theme === "light" ? "dark" : "light";
    setTheme(nextTheme);
    document.documentElement.classList.toggle("theme-dark", nextTheme === "dark");
    window.localStorage.setItem("agent-interview-lab-theme", nextTheme);
  }

  return (
    <div className="min-h-screen bg-halo px-4 py-4">
      <div className="mx-auto flex max-w-[1600px] gap-4">
        <Sidebar />
        <main className="min-h-[calc(100vh-2rem)] flex-1 overflow-hidden rounded-[32px] border border-white/60 bg-white/50 p-6 backdrop-blur transition-colors duration-300">
          <div className="mb-6 flex items-center justify-end">
            <button
              type="button"
              onClick={toggleTheme}
              className="inline-flex items-center gap-2 rounded-2xl border border-slate-200 bg-white/80 px-4 py-2 text-sm font-medium text-slate-700 shadow-soft transition hover:border-slate-300 hover:bg-white"
              aria-label={`Switch to ${theme === "light" ? "dark" : "light"} mode`}
            >
              {theme === "light" ? <MoonStar className="h-4 w-4" /> : <SunMedium className="h-4 w-4" />}
              <span>{theme === "light" ? "Dark mode" : "Light mode"}</span>
            </button>
          </div>
          {children}
        </main>
      </div>
    </div>
  );
}
