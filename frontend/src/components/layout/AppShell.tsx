import type { PropsWithChildren } from "react";
import { Sidebar } from "./Sidebar";

export function AppShell({ children }: PropsWithChildren) {
  return (
    <div className="min-h-screen bg-halo px-4 py-4">
      <div className="mx-auto flex max-w-[1600px] gap-4">
        <Sidebar />
        <main className="min-h-[calc(100vh-2rem)] flex-1 overflow-hidden rounded-[32px] border border-white/60 bg-white/50 p-6 backdrop-blur">
          {children}
        </main>
      </div>
    </div>
  );
}

