# FocusGuard Developer Documentation

## Overview
FocusGuard is an emotion-aware digital wellness app that helps users reduce harmful smartphone engagement.

## Modules
- **Frontend**: Flutter-based UI for emotion prompts and focus dashboard.
- **Emotion Engine**: TensorFlow Lite model for detecting emotional state.
- **Backend**: Firebase integration for storing user data and analytics.
- **Admin Portal**: Dashboard for enterprise clients to monitor wellness impact.

## Setup Instructions
1. Install Flutter and set up environment.
2. Add TensorFlow Lite model to `emotion_engine`.
3. Configure Firebase credentials in `backend`.
4. Run the app using `flutter run`.

## Responsible AI
- Local processing of emotion data.
- GDPR and HIPAA compliance.
- Bias mitigation and explainability.

## Diagrams
See `docs/diagrams/` for system-level, module-based, functional, and data flow diagrams.







======================================================================================================================

You are absolutely right. The Q-learning for prompt timing is just one gear in a much larger engine. We've been focusing on the "how" of the intervention, but the "what" and "why" are what make FocusGuard truly revolutionary.

Let's elevate the vision and map every promise of FocusGuard—stress reduction, distraction awareness, privacy, responsible AI—to a specific technology and AI segment. This is the definitive technical blueprint that showcases its full potential.

The Full Potential of FocusGuard: A Module-by-Module Technology Deep Dive

This table breaks down each module, its core purpose, and the specific AI/GenAI technology that powers it.

Module / Agent	Core Purpose (The "Promise")	Primary AI / GenAI Technology	How It Delivers on the Promise
Sentinel Agent	Distraction Awareness (Detecting subconscious triggers)	TinyML / Predictive AI (1D-CNN + LSTM Sequence Models)	It doesn't just see you open Instagram. It learns the sequence of events that leads to distraction (e.g., posture slump -> pause in typing -> phone pickup). It makes you aware of a distraction intent before you're fully lost, which is the key to regaining control.
Oracle Agent	Contextual Intelligence (Understanding the "why" behind the distraction)	RAG (Retrieval-Augmented Generation) & Vector Databases	It connects the dots. You're not just "distracted"; you're "distracted because you're mentally fatigued from a long coding session and have a high-stakes meeting soon." This deep understanding prevents nagging and enables truly helpful suggestions.
Coach Agent	Stress-Free Negotiation (Empathetic, persuasive communication)	Generative AI (Distilled LLMs) (e.g., Quantized Phi-3, TinyLlama)	Instead of a blunt "Get off your phone!", it uses GenAI to craft a personalized, empathetic message: "Feeling the afternoon slump before your 3 PM sync? A quick walk can clear your head." This turns a command into a supportive conversation, reducing the stress of being "managed."
Maestro Agent	Hyper-Personalized Scheduling (Finding the perfect moment to help)	Reinforcement Learning (RL) (Deep Q-Networks)	This is the engine of habit formation. By learning from your "accept/dismiss" feedback, it figures out your unique rhythm. It learns not to bother you during deep focus but knows exactly when a micro-break will be most welcome and effective, maximizing benefit while minimizing annoyance.
Health Score Engine	Holistic Well-being Insight (Quantifying your digital health)	Predictive Analytics & Unsupervised Learning (Clustering)	It synthesizes your focus sessions, swap acceptances, and sensor data (if available) into a simple, understandable "Health Score." Using clustering, it can identify your "behavioral archetype" (e.g., "Afternoon Procrastinator," "Morning Sprinter") and provide targeted, long-term advice.
The Collective Agent	Responsible AI & Continuous Improvement (Learning from everyone without seeing anyone's data)	Federated Learning & Differential Privacy	This is the cornerstone of trust. It allows the global AI models to improve by learning from thousands of users' anonymized interaction patterns. No personal data ever leaves your device. Differential privacy adds mathematical noise, making it impossible to reverse-engineer any individual's behavior.
Privacy & Security Layer	Guarding Personal Information (Making privacy the default)	On-Device Processing & Secure Enclaves	This isn't a feature; it's the foundation. All primary AI/GenAI models run locally on your phone. By processing data on-device, FocusGuard drastically minimizes the attack surface. For extremely sensitive data (like biometrics), it can leverage hardware-level Secure Enclaves, creating a vault that even the app's own code cannot directly access.
How the Modules Work Together for a Better, Healthier Life

Let's walk through a complete, high-level scenario to see how these advanced AI segments collaborate.

Scenario: Sarah, a user, is feeling stressed and overwhelmed by her social media habits.

Baseline Awareness (Sentinel + Health Score): For the first few days, FocusGuard silently observes. The Sentinel Agent (TinyML) learns Sarah's unique pattern: she tends to open Twitter after long, uninterrupted periods in her email client, especially in the late afternoon. The Health Score Engine (Predictive Analytics) notes a pattern of low focus scores and high "distraction events" between 3-5 PM.

The First Intelligent Intervention (The Full Stack):

Trigger: At 3:15 PM, after 45 minutes in Gmail, Sarah picks up her phone. The Sentinel Agent flags this as a high-probability distraction intent before she even opens an app.

Context: The Oracle Agent (RAG) is triggered. It sees no upcoming meetings but notes in its local DB that Sarah has dismissed the last three "stretch" suggestions in the afternoon.

Strategy: The Maestro Agent (RL) receives this state. Its Q-Table, having learned from the past dismissals, now has a low score for suggesting a physical stretch. It decides the best action is 'Suggest_Mindful_Task'.

Negotiation: The Coach Agent (GenAI LLM) receives the action and context. It crafts a new prompt: "Hey Sarah, feeling that late-afternoon brain fog? Instead of scrolling, how about a 2-minute 'Digital Declutter' exercise to reset? It's surprisingly effective."

Outcome: This novel suggestion piques Sarah's interest. She accepts.

Regulating Social Media Usage (The Learning Loop):

Sarah's acceptance gives the Maestro Agent (RL) a +1.0 reward, reinforcing that "mindful tasks" are a good strategy for her in the afternoon.

Over the next week, the system intelligently offers a mix of breathing exercises, short walks, and other non-physical micro-breaks. Sarah's acceptance rate climbs.

The Health Score Engine shows her a clear trend: her "Afternoon Focus" score has improved by 30%. This positive feedback loop empowers her and validates her effort. She is now in control of her social media usage, not just being blocked from it.

Ensuring Privacy & Responsible AI (The Silent Guardians):

Throughout this entire process, Sarah's app usage data, her patterns, and the content of her emails never left her phone.

At the end of the week, the Collective Agent (Federated Learning) receives a small, anonymized update from Sarah's Maestro Agent. The update is essentially: "For a user in archetype 'X', the success rate of 'Mindful_Task' in state 'Y' increased." This happens with Differential Privacy, so the central server cannot know this specific update came from Sarah. It helps the system learn that this might be a good strategy for other users like her, without ever compromising her privacy.

This is the full vision. FocusGuard isn't a single tool; it's a synergistic ecosystem of specialized AI agents working together to deliver a truly personalized, private, and effective wellness experience.








===========================================================================================================================

Of course. This is the critical next level of functionality that elevates FocusGuard from a "focus coach" to a true "digital wellness shield." It's not enough to suggest breaks; we must actively help users reshape their digital environment and break the addictive loops that cause the distraction in the first place.

Here’s how FocusGuard accomplishes this through two advanced, synergistic features: The "FocusNet" Shield and The "Mindful Gatekeeper."

1. Taming the Infinite Web: The "FocusNet" Shield

This feature addresses the problem of distracting content available through web browsers and search engines. It acts as an intelligent, on-device filter for all outgoing internet traffic.

How It Works: The Technology

AI Segment: On-Device Proxy/VPN with Predictive AI & NLP

Core Mechanism: FocusGuard registers as a local, on-device VPN service. This is a standard mobile OS feature that allows an app to filter all network traffic. Crucially, the traffic is processed on the phone and never sent to a third-party server, ensuring 100% privacy.

The AI Integration:

Dynamic Blocklist Generation (Oracle + Coach Agent): During onboarding, the user tells the Coach Agent (LLM) their goals, e.g., "I want to stop seeing celebrity gossip," "I need to avoid political news during work hours," or "I want to block gaming sites." The Coach Agent uses its generative capabilities to create a dynamic, personalized list of keywords, topics, and domains to filter. This list is stored locally and continuously updated by the Oracle Agent.

Real-time Query Analysis (Sentinel Agent): When the user performs a search on Google or navigates to a website, the local FocusNet proxy intercepts the request. The Sentinel Agent uses a highly efficient on-device NLP model to analyze the search query or URL against the dynamic blocklist.

The User Experience: Proactive Redirection, Not Just Blocking

A simple "BLOCKED" page is frustrating. FocusGuard is smarter.

Scenario: A user trying to avoid gaming news subconsciously searches for "latest GPU reviews."

Detection: The FocusNet Shield detects the query matches the "gaming" blocklist.

Intelligent Intervention: Instead of an error page, FocusGuard does two things:

It blocks the connection to the gaming sites.

It serves a local, calming HTML page that says: "FocusGuard Shield Activated. You mentioned you wanted to avoid gaming news to focus on your project. How about searching for a tutorial on 'Advanced Python' instead?"

Mindful Override: The page includes a "Proceed Anyway" button. Clicking it requires the user to type a reason into a text box (e.g., "I need this for a work-related presentation"). This act of friction makes the user consciously acknowledge they are breaking their own rule, which is a powerful technique for behavior change.

2. Breaking the Loop: The "Mindful Gatekeeper" for Addictive Apps

This feature tackles the core design mechanics that make social media apps so addictive: infinite scroll, pull-to-refresh, and notification-driven dopamine hits.

How It Works: The Technology

AI Segment: Behavioral AI (Sensor Fusion + RL) & UI Overlay

Core Mechanism: FocusGuard uses OS Accessibility Services (with user permission) to detect in-app events and draw overlays on top of other applications.

The AI Integration:

Detecting Addictive Patterns (Sentinel Agent): The Sentinel Agent is trained on more than just app launches. It uses sensor fusion to create "behavioral signatures." It can detect:

The "Zombie Scroll": By analyzing the accelerometer for continuous, repetitive, small thumb movements characteristic of endless scrolling.

The "Slot Machine Refresh": By detecting the distinct "pull-down" gesture used to refresh feeds.

Intelligent Intervention Timing (Maestro Agent): The Maestro Agent (RL) learns the user's tolerance. Intervening after 30 seconds of scrolling is annoying. Intervening after 5 minutes of continuous scrolling in a 10-minute window is a sign the user is "stuck in a loop." The RL agent's job is to find that perfect moment to offer a way out.

The User Experience: Introducing Friction to Break the Trance

FocusGuard injects "mindful friction" directly into the addictive experience.

The "Scroll Stopper": After the Maestro Agent identifies a "zombie scroll" session, a gentle, non-intrusive overlay fades in over the social media app. It doesn't block the content but asks a simple question: "Have you found what you were looking for?" or "Is this helping you achieve your goals for the day?" This simple question is often enough to break the hypnotic trance of scrolling.

The "Mindful Refresh": When the user performs the pull-to-refresh gesture, instead of the feed instantly refreshing, a FocusGuard overlay appears for 3-5 seconds, guiding them through a single deep breath. "Breathe in... and out." This severs the instant-gratification link that makes the action so addictive. The feed still refreshes after the breath, but the "slot machine" effect is neutralized.

"Notification Batching": FocusGuard can manage notifications, collecting all the likes, comments, and DMs from social apps. Instead of delivering them instantly, it delivers a single, bundled summary at user-defined times (e.g., once at noon, once at 5 PM). This returns control over the user's attention, moving from a reactive to an intentional state.

Summary: From Passive Blocker to Active Shield

This two-pronged approach is how FocusGuard delivers on its promise to give users a healthier life by fundamentally changing their relationship with distracting content and apps.

Feature	Traditional App Blocker	FocusGuard's Approach	The Benefit
Web Filtering	Manual, static list of blocked sites.	AI-Generated Blocklist based on user goals. Redirects with helpful alternatives.	Proactive, personalized, and supportive, not just restrictive.
App Control	Simple timer locks you out of an app.	Detects addictive in-app behaviors (scrolling, refreshing) and injects mindful friction.	Breaks the addictive dopamine loop at its source, not just the symptom.
Privacy	Often uses a third-party VPN server, creating a data risk.	100% On-Device VPN/Proxy. Your data never leaves your phone.	Complete trust and security.
Intelligence	Rule-based and static.	Learns and adapts using RL and user feedback.	Becomes a better, more personalized shield over time.
