---
name: user-interface
description: Use when building or changing user interfaces - web pages, forms, desktop windows, buttons, layouts.
note: User interfaces (web and desktop) - consistency, error messages, no freezing, forms, accessibility.
keywords: [ui, gui, interface, window, button, form, page, html, css, layout, dialog, menu, screen, widget]
enabled: true
always: false
---
# User interfaces

## Consistency
- Copy existing screens: same widgets/components, spacing, colors, fonts and wording.
- Use the project's UI framework and component library. Do not add another.

## The user always knows what happens
- Long actions: show progress or a busy state, disable the button to stop double clicks.
- Errors: a clear message with what happened and what to do. Never fail silently.
- Important actions: a short confirmation.
- Empty states: a helpful message instead of a blank area.

## Never freeze the UI
- Desktop (Qt/PySide, WPF, WinForms, Tkinter): long work (network, big files, AI calls) runs in a worker thread.
  Update the UI only from the UI thread (signals, Dispatcher, Invoke).
- Web: async calls with loading states.

## Forms
- Validate input and show the error next to the field.
- Keep what the user typed when there is an error.
- Mark required fields. Use the right input types (number, email, date).

## Accessibility
- Every button and field has a clear label. Images have alt text (web).
- Keyboard works: sensible Tab order, Enter submits, Esc closes dialogs.
- Enough contrast. Web layouts work on small screens.

## Keep logic out of UI code
- UI collects input and shows results. Rules and data access live in separate functions/modules.
