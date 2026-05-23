# ✨ Phobia Analyzer

Welcome to **Phobia Analyzer**, a state-of-the-art Single Page Web Application (SPA) designed to act as a professional, premium clinical dashboard for tracking, analyzing, and desensitizing phobias. 

Synthesizing clean developer-centric tool design with calm aesthetics, Phobia Analyzer implements the **"Clinical Serenity" (Aura Logic)** design system to deliver structured, high-fidelity tracking that respects user privacy and offers robust offline capabilities.

---

## 🎨 Design System & Aesthetic Fundamentals

PhobiaGram is built from the ground up on the **Aura Logic / Clinical Serenity** dark-mode framework, ensuring reduced visual fatigue and a digital sanctuary feel.

*   **Dark-First Modernism**: Grounded on a deep cosmic palette consisting of a rich dark violet-indigo canvas (`#0F0A1E`) to limit ocular strain and lower cognitive stress thresholds.
*   **Luminous Glassmorphism**: Interactive cards and side navigation menus utilize frosted-glass layering (`rgba(29, 24, 45, 0.6)`) with `24px` backdrop blurs and micro-thin borders (`0.5px solid rgba(255, 255, 255, 0.06)`) to simulate physical elevation.
*   **Aura Glow Accents**: Semantic interactions use glowing primary purple gradients (`#7C3AED`) and clean emerald/mint highlights (`#68DBA9`) representing growth, calm, and positive exposure milestones.
*   **Typographic Harmony**: Structured display text uses the geometric, open apertures of **Sora** to invite readability, while all clinical metrics, data rows, and reading sections are set in high-legibility **Inter**.

---

## 🧠 Architectural Bases & Core Fundamentals

PhobiaGram replaces clunky database overheads and network latency with highly responsive, localized browser engines:

### 1. Offline-First LocalStorage Data Engine
A privacy-respecting client-side database schema manages patient diagnostics. It maps all diaries, journals, check-ins, assessment scores, and systematic exposure logs straight to browser storage:
```javascript
// Local Database Schema Foundations
const DB_VERSION = 1;
const STORE_NAME = "PhobiaGramSessionLogs";
```
This guarantees zero data leaks and instantaneous, offline-ready retrieval.

### 2. Web Audio Healing Synthesizer (No Downloads!)
The CBT Guided Metronome dynamically synthesizes deep, soothing soundwaves on-the-fly using the HTML5 browser **Web Audio API** (`AudioContext`). It utilizes frequency-tuned Solfeggio oscillations:
*   **380Hz / 432Hz / 528Hz** pure sine and triangle wave oscillators.
*   Enforces smooth exponential gain ramping (`gainNode.gain.exponentialRampToValueAtTime`) to avoid popping or jarring clicks, ensuring a soft auditory pulse.

### 3. Empathetic AI Chatbot with Rule-Based Local Fallback
Allows clinical coping conversations to leverage advanced models:
*   **API Interfacing**: Fully supports dynamic API connections for **Google Gemini 1.5 Flash** and **OpenAI GPT-3.5-Turbo**, configurable inside the secure user settings console.
*   **Empathetic Local Fallback**: If no internet connection is present or API keys are left unconfigured, a client-side, local NLP rule-engine parses input message sentiments and dynamic trigger words to instantly return empathetic, scientifically-vetted CBT advice.

---

## ☁️ Enterprise Cloud Infrastructure & Sync Architecture

PhobiaGram has transitioned from a localized client-side application into a secure, corporate-grade enterprise web system powered by **Supabase** and **Google OAuth**, deployed globally on **Vercel**.

```mermaid
graph TD
    UI[PhobiaGram SPA UI] --> Auth[Supabase Auth Engine]
    UI --> DB[Supabase Sync Engine]
    Auth --> GOAuth[Google OAuth Provider]
    DB --> Postgres[(Supabase PostgreSQL DB)]
    UI --> LocalStorage[(LocalStorage Fallback)]
```

### 1. Unified Cloud Synchronization Engine
When a user is authenticated, the custom sync engine dynamically bridges local states with the PostgreSQL database:
*   **Dual-Storage Bridge**: If the client is disconnected or unconfigured, the application runs entirely offline using a privacy-focused **LocalStorage Engine**. Once connected, it seamlessly upgrades to real-time cloud operations.
*   **Offline-to-Online Merge Algorithm**: Upon signing in with Google, any guest data created during local sessions is merged chronologically with existing cloud history. If duplicate date conflicts occur, the cloud state is treated as the single source of truth.
*   **Background Persist Operations**: Checking in, updating diary logs, scoring self-assessments, or receiving empathetic replies triggers non-blocking asynchronous upsert writes to Supabase.

### 2. High-Performance Relational Schema (`schema.sql`)
Our backend leverages PostgreSQL with the following decoupled, normalized structures:
*   `profiles`: Automatically synced table via database triggers on user signup (`auth.users`), housing user display names, email, and Google avatars.
*   `checkins`: Tracks chronological distress rankings (1-10) and notes.
*   `journals`: Connects detailed diary texts, sentiment calculations, and parsed trigger arrays.
*   `quiz_history`: Stores structured DSM-5 diagnostic metrics inside high-performance `JSONB` array formats.
*   `chat_history`: Preserves continuous chatbot transcripts securely under user IDs.

### 3. Comprehensive Row-Level Security (RLS)
Security is architected directly into the database. Enable RLS on all tables to ensure users can only `SELECT`, `INSERT`, or `UPDATE` their own data, shielding customer healthcare information:
```sql
ALTER TABLE checkins ENABLE ROW LEVEL SECURITY;
CREATE POLICY "Users can manage their own checkins" ON checkins 
    FOR ALL TO authenticated USING (auth.uid() = user_id);
```

---

## 🔬 Feature Breakdown & Clinical Modules


```
 ┌────────────────────────────────────────────────────────┐
 │                      PHOBIAGRAM                        │
 ├──────────────┬─────────────────────────────────────────┤
 │  Sidebar     │ 📊 Welcome Greeting & Trend Charts      │
 │  Navigation  │ 🧩 Quick Daily Check-in & Value Slider  │
 ├──────────────┼─────────────────────────────────────────┤
 │ 📁 Explorer  │ 🧭 DSM-5 Phobia Database Bento Grid     │
 │ 🗣️ AI Chat   │ 🌬️ CBT Respiration & Grounding Engine   │
 │ 📝 Journal   │ 🪜 Systematic 5-Step Fear Exposure Nodes│
 │ 🏥 Diagnostics│ 📈 Clinical Population Sparklines & Logs│
 └──────────────┴─────────────────────────────────────────┘
```

### A. The Home Dashboard & Daily Check-In
*   **Dynamic Date Greeting**: Formats standard localization dates seamlessly into clean displays.
*   **Sliding Value-Ball Slider**: A custom anxiety logarithmic slider utilizing horizontal translation calculations to glide a glowing floating badge (`#checkin-value-ball`) across check-in ranges (1-10), triggering real-time emoji and status translations.
*   **Trend Charting**: Renders standard historical anxiety lines powered by **Chart.js** with elegant grid color fades.

### B. Bento-Style Phobia Explorer
*   Integrates the complete roster of **17 major phobias** mapped to professional DSM-5 diagnostic categories.
*   Features a **Bento Grid** highlighting recommended cognitive modules:
    *   *Progressive Desensitization Card*: Styled with fluid waves background and routed to Systematic Exposure.
    *   *Cognitive Reframing Card*: Incorporates a pure CSS progress completion tracker bar.

### C. Guided Exercises & Systematic SerenePath Logger
*   **4-7-8 Breathing Ring**: Circular expansion and contraction timers synced visually with glowing color changes (Teal for Inhale, Amber Gold for Hold, Emerald for Exhale).
*   **5-Step Systematic Exposure Cockpit**: Loads circular node routes representing progressive exposure targets for selected phobias. Allows users to click nodes, view objective prompts, run a live stopwatch timer, slide distress subjective units (SUDs), and commit data to history.

### D. Therapist Caseload Analytics & Clinical Reports
*   **Population Dashboard**: Switches between individual Patient summaries and **Therapist Analytics**.
*   **Activity Bar Graphs**: Displays clinical activity metrics utilizing pure CSS layouts.
*   **Patient Register Sparklines**: Projects patient trajectories inside tables with lightweight, high-performance **pure CSS mood sparklines** avoiding heavy graph rendering loops.
*   **Printer-Ready Output**: Features print-media CSS styles (`@media print`) that remove sidebars, headers, and backgrounds to render a clean, standard clinical diagnostics form ready for hand-over.

---

## 🛠️ Verification, Diagnostics, & Local Launch

PhobiaGram operates zero-dependency and launches instantly:

### Direct Launch
Open your terminal in the repository directory and spin up a lightweight dev server to access features and prevent file-protocol restrictions:
```bash
# Start with Python 3
python3 -m http.server 8000
```
Then visit: `http://localhost:8000`

### Clinical Diagnostic Verification
*   **Trigger Words Parser**: The Journal's sentiment engine runs client-side checking of 30+ panic indicators (e.g., "panic", "fear", "anxious") mapping immediate mental trigger scores.
*   **DSM-5 Scoring Ranges**: The Self-Assessment computes standardized indexes:
    *   *Score <= 15*: Mild (Green)
    *   *Score 16 - 25*: Moderate (Orange)
    *   *Score > 25*: Severe (Red)
