# 🎨 Frontend Lead Report - Sprint 0
**Agent:** @frontend_lead  
**Date:** 2026-04-10  
**Status:** 🟡 Planning Phase

---

## 🖼️ UI Architecture

### Technology Choice: Electron + React + TypeScript

**Rationale:**
- Cross-platform (Windows, macOS, Linux)
- Web technology familiarity
- Access to native features
- Single codebase for all platforms
- Good ecosystem and community support

---

## 📐 Component Architecture

```
App
├── Layout
│   ├── Sidebar
│   │   ├── Navigation
│   │   └── DownloadQueue
│   └── MainContent
│       ├── Header
│       └── PageContent
│
├── Pages
│   ├── Home (Download)
│   │   ├── URLInput
│   │   ├── VideoPreview
│   │   ├── QualitySelector
│   │   └── DownloadButton
│   ├── History
│   │   ├── DownloadList
│   │   └── DownloadItem
│   └── Settings
│       ├── GeneralSettings
│       ├── DownloadSettings
│       └── AppearanceSettings
│
└── Modals
    ├── ProgressDialog
    ├── ErrorDialog
    └── ConfirmDialog
```

---

## 🎯 Key Components Design

### 1. URL Input Component

```tsx
// components/URLInput.tsx
interface URLInputProps {
  onUrlValidated: (url: string, platform: Platform) => void;
  disabled?: boolean;
}

const URLInput: React.FC<URLInputProps> = ({ onUrlValidated, disabled }) => {
  const [url, setUrl] = useState('');
  const [isValidating, setIsValidating] = useState(false);
  const [error, setError] = useState<string | null>(null);

  const handlePaste = async (e: ClipboardEvent) => {
    // Auto-validate pasted URLs
  };

  return (
    <div className="url-input-container">
      <input
        type="url"
        value={url}
        onChange={(e) => setUrl(e.target.value)}
        placeholder="Paste YouTube or Instagram URL..."
        disabled={disabled}
      />
      <Button onClick={handleValidate} loading={isValidating}>
        Fetch Info
      </Button>
      {error && <ErrorMessage message={error} />}
    </div>
  );
};
```

### 2. Video Preview Component

```tsx
// components/VideoPreview.tsx
interface VideoPreviewProps {
  videoInfo: VideoInfo;
  onQualitySelect: (quality: QualityOption) => void;
  onFormatSelect: (format: 'mp4' | 'mp3' | 'webm') => void;
}

const VideoPreview: React.FC<VideoPreviewProps> = ({ 
  videoInfo, 
  onQualitySelect,
  onFormatSelect 
}) => {
  return (
    <div className="video-preview">
      <img src={videoInfo.thumbnail} alt={videoInfo.title} />
      <div className="video-info">
        <h3>{videoInfo.title}</h3>
        <p className="meta">
          <span>{formatDuration(videoInfo.duration)}</span>
          <span>{videoInfo.platform}</span>
        </p>
      </div>
      <QualitySelector 
        options={videoInfo.availableQualities}
        onSelect={onQualitySelect}
      />
      <FormatSelector onSelect={onFormatSelect} />
    </div>
  );
};
```

### 3. Download Progress Component

```tsx
// components/DownloadProgress.tsx
interface DownloadProgressProps {
  download: Download;
  onCancel: (id: string) => void;
  onOpen: (path: string) => void;
}

const DownloadProgress: React.FC<DownloadProgressProps> = ({
  download,
  onCancel,
  onOpen
}) => {
  const { status, progress, speed, eta } = download;

  return (
    <div className={`download-item status-${status}`}>
      <div className="progress-bar">
        <div 
          className="progress-fill" 
          style={{ width: `${progress}%` }}
        />
      </div>
      <div className="download-info">
        <span className="title">{download.title}</span>
        <span className="stats">
          {progress}% • {speed} • ETA: {eta}
        </span>
      </div>
      <div className="actions">
        {status === 'downloading' && (
          <Button variant="danger" onClick={() => onCancel(download.id)}>
            Cancel
          </Button>
        )}
        {status === 'completed' && (
          <Button onClick={() => onOpen(download.filePath)}>
            Open Folder
          </Button>
        )}
      </div>
    </div>
  );
};
```

---

## 🗃️ State Management (Zustand)

```ts
// store/downloadStore.ts
interface DownloadState {
  activeDownloads: Download[];
  history: DownloadRecord[];
  settings: AppSettings;
  
  // Actions
  addDownload: (download: Download) => void;
  updateDownload: (id: string, updates: Partial<Download>) => void;
  removeDownload: (id: string) => void;
  cancelDownload: (id: string) => Promise<void>;
  addToHistory: (record: DownloadRecord) => void;
  updateSettings: (settings: Partial<AppSettings>) => void;
}

export const useDownloadStore = create<DownloadState>((set, get) => ({
  activeDownloads: [],
  history: [],
  settings: defaultSettings,
  
  addDownload: (download) => 
    set((state) => ({ 
      activeDownloads: [...state.activeDownloads, download] 
    })),
  
  updateDownload: (id, updates) =>
    set((state) => ({
      activeDownloads: state.activeDownloads.map(d =>
        d.id === id ? { ...d, ...updates } : d
      )
    })),
  
  // ... other actions
}));
```

---

## 🎨 Design System

### Color Palette

```ts
// theme/colors.ts
export const colors = {
  // Primary
  primary: {
    50: '#EEF2FF',
    100: '#E0E7FF',
    500: '#6366F1', // Main brand color
    600: '#4F46E5',
    700: '#4338CA',
  },
  
  // Status
  success: '#10B981',
  warning: '#F59E0B',
  error: '#EF4444',
  info: '#3B82F6',
  
  // Neutral
  gray: {
    50: '#F9FAFB',
    100: '#F3F4F6',
    500: '#6B7280',
    800: '#1F2937',
    900: '#111827',
  },
  
  // Platform specific
  youtube: '#FF0000',
  instagram: '#E4405F',
};
```

### Typography

```ts
// theme/typography.ts
export const typography = {
  fontFamily: {
    sans: ['Inter', 'system-ui', 'sans-serif'],
    mono: ['JetBrains Mono', 'monospace'],
  },
  fontSize: {
    xs: '0.75rem',
    sm: '0.875rem',
    base: '1rem',
    lg: '1.125rem',
    xl: '1.25rem',
    '2xl': '1.5rem',
  },
};
```

---

## 📱 Responsive Layout

```tsx
// layouts/MainLayout.tsx
const MainLayout: React.FC<{ children: React.ReactNode }> = ({ children }) => {
  const [sidebarOpen, setSidebarOpen] = useState(true);
  
  return (
    <div className="app-layout">
      <Sidebar 
        open={sidebarOpen} 
        onClose={() => setSidebarOpen(false)}
      />
      <main className="main-content">
        <Header onMenuClick={() => setSidebarOpen(!sidebarOpen)} />
        {children}
      </main>
    </div>
  );
};
```

---

## 🔌 IPC Communication (Electron)

```ts
// preload/types.ts
export interface IElectronAPI {
  // Download
  getVideoInfo: (url: string) => Promise<VideoInfo>;
  startDownload: (options: DownloadOptions) => Promise<string>;
  cancelDownload: (id: string) => Promise<void>;
  getActiveDownloads: () => Promise<Download[]>;
  
  // History
  getHistory: () => Promise<DownloadRecord[]>;
  clearHistory: () => Promise<void>;
  
  // Settings
  getSettings: () => Promise<AppSettings>;
  saveSettings: (settings: AppSettings) => Promise<void>;
  
  // System
  openFolder: (path: string) => Promise<void>;
  selectDownloadFolder: () => Promise<string>;
}
```

---

## 📋 Implementation Checklist

- [ ] Setup Electron + Vite + React template
- [ ] Configure TypeScript
- [ ] Setup TailwindCSS for styling
- [ ] Create component library
- [ ] Implement state management
- [ ] Build URL input component
- [ ] Build video preview component
- [ ] Build progress tracking UI
- [ ] Build history page
- [ ] Build settings page
- [ ] Implement IPC communication
- [ ] Add error boundaries
- [ ] Add loading states
- [ ] Implement dark/light theme
- [ ] Write component tests

---

## 🧪 Testing Approach

- **Unit Tests**: Jest + React Testing Library
- **E2E Tests**: Playwright
- **Visual Regression**: Chromatic (optional)

---

*Ready to begin frontend development upon architecture approval*
