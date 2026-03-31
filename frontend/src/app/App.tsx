import { Route, Routes } from "react-router-dom";
import { AppShell } from "../components/layout/AppShell";
import { DashboardPage } from "../features/dashboard/DashboardPage";
import { DocumentsPage } from "../features/documents/DocumentsPage";
import { ActiveSessionPage } from "../features/interviews/ActiveSessionPage";
import { NewInterviewPage } from "../features/interviews/NewInterviewPage";
import { SessionReviewPage } from "../features/review/SessionReviewPage";
import { SettingsPage } from "../features/settings/SettingsPage";

export function App() {
  return (
    <AppShell>
      <Routes>
        <Route path="/" element={<DashboardPage />} />
        <Route path="/interviews/new" element={<NewInterviewPage />} />
        <Route path="/interviews/active/:sessionId" element={<ActiveSessionPage />} />
        <Route path="/sessions" element={<SessionReviewPage />} />
        <Route path="/documents" element={<DocumentsPage />} />
        <Route path="/settings" element={<SettingsPage />} />
      </Routes>
    </AppShell>
  );
}

