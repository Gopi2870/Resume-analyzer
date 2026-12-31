import React from 'react';
import { BrowserRouter, Navigate, Route, Routes } from 'react-router-dom';
import { AuthProvider } from './contexts/AuthContext';
import { ProtectedRoute } from './components/ProtectedRoute';
import { DashboardLayout } from './layouts/DashboardLayout';
import { LandingPage } from './pages/LandingPage';
import { LoginPage } from './pages/LoginPage';
import { RegisterPage } from './pages/RegisterPage';
import { ForgotPasswordPage } from './pages/ForgotPasswordPage';
import { OnboardingPage } from './pages/OnboardingPage';
import { DashboardPage } from './pages/DashboardPage';
import { ResumeUploadPage } from './pages/ResumeUploadPage';
import { ResumeLibraryPage } from './pages/ResumeLibraryPage';
import { ResumePreviewPage } from './pages/ResumePreviewPage';
import { ResumeAnalysisReportPage } from './pages/ResumeAnalysisReportPage';
import { ATSScoreDashboardPage } from './pages/ATSScoreDashboardPage';
import { SkillsAnalysisPage } from './pages/SkillsAnalysisPage';
import { ExperienceAnalysisPage } from './pages/ExperienceAnalysisPage';
import { JobMatchingDashboardPage } from './pages/JobMatchingDashboardPage';
import { SkillGapAnalysisPage } from './pages/SkillGapAnalysisPage';
import { AICareerAssistantPage } from './pages/AICareerAssistantPage';
import { ResumeBuilderPage } from './pages/ResumeBuilderPage';
import { CoverLetterGeneratorPage } from './pages/CoverLetterGeneratorPage';
import { InterviewPrepPage } from './pages/InterviewPrepPage';
import { AnalysisHistoryPage } from './pages/AnalysisHistoryPage';
import { ProfilePage } from './pages/ProfilePage';
import { SettingsPage } from './pages/SettingsPage';
import { PricingPage } from './pages/PricingPage';
import { AdminDashboardPage } from './pages/AdminDashboardPage';

export function App(): React.ReactElement {
  return (
    <AuthProvider>
      <BrowserRouter>
        <Routes>
          <Route path="/" element={<LandingPage />} />
          <Route path="/pricing" element={<PricingPage />} />
          <Route path="/login" element={<LoginPage />} />
          <Route path="/register" element={<RegisterPage />} />
          <Route path="/forgot-password" element={<ForgotPasswordPage />} />
          <Route path="/onboarding" element={<ProtectedRoute><OnboardingPage /></ProtectedRoute>} />
          <Route element={<ProtectedRoute><DashboardLayout /></ProtectedRoute>}>
            <Route path="/dashboard" element={<DashboardPage />} />
            <Route path="/resumes" element={<ResumeLibraryPage />} />
            <Route path="/resumes/upload" element={<ResumeUploadPage />} />
            <Route path="/resumes/:id" element={<ResumePreviewPage />} />
            <Route path="/resumes/:id/analysis" element={<ResumeAnalysisReportPage />} />
            <Route path="/ats" element={<ATSScoreDashboardPage />} />
            <Route path="/skills" element={<SkillsAnalysisPage />} />
            <Route path="/experience" element={<ExperienceAnalysisPage />} />
            <Route path="/jobs" element={<JobMatchingDashboardPage />} />
            <Route path="/resumes/:id/skill-gap" element={<SkillGapAnalysisPage />} />
            <Route path="/assistant" element={<AICareerAssistantPage />} />
            <Route path="/builder" element={<ResumeBuilderPage />} />
            <Route path="/cover-letter" element={<CoverLetterGeneratorPage />} />
            <Route path="/interview" element={<InterviewPrepPage />} />
            <Route path="/history" element={<AnalysisHistoryPage />} />
            <Route path="/profile" element={<ProfilePage />} />
            <Route path="/settings" element={<SettingsPage />} />
            <Route path="/admin" element={<AdminDashboardPage />} />
          </Route>
          <Route path="*" element={<Navigate to="/" replace />} />
        </Routes>
      </BrowserRouter>
    </AuthProvider>
  );
}

export default App;
