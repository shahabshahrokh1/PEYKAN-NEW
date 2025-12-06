'use client';

/**
 * Theme Context - Manages light/dark theme with intelligent defaults
 * 
 * Documentation: /docs/features/THEME_AND_LANGUAGE_SYSTEM.md
 * 
 * Priority Order:
 * 1. User's saved preference (LocalStorage)
 * 2. System color scheme preference (prefers-color-scheme)
 * 3. Default to Light Mode
 */

import React, { createContext, useContext, useEffect, useState } from 'react';

type Theme = 'light' | 'dark';

interface ThemeContextType {
  theme: Theme;
  toggleTheme: () => void;
  setTheme: (theme: Theme) => void;
}

const ThemeContext = createContext<ThemeContextType | undefined>(undefined);

export function ThemeProvider({ children }: { children: React.ReactNode }) {
  const [theme, setThemeState] = useState<Theme>('light');
  const [mounted, setMounted] = useState(false);

  useEffect(() => {
    setMounted(true);

    /**
     * Theme Priority Logic:
     * 1. User's saved preference (highest priority)
     * 2. System color scheme preference
     * 3. Default to light mode (fallback)
     * 
     * This ensures:
     * - User choices are always respected
     * - System preferences are honored when no explicit choice exists
     * - Light mode is the default for users without preferences
     */

    try {
      // Priority 1: Check for saved user preference in localStorage
      const savedTheme = localStorage.getItem('theme') as Theme;

      // Validate savedTheme to ensure it's a valid theme value
      if (savedTheme && (savedTheme === 'light' || savedTheme === 'dark')) {
        // User has explicitly chosen a theme - respect it
        setThemeState(savedTheme);
        if (savedTheme === 'dark') {
          document.documentElement.classList.add('dark');
        } else {
          document.documentElement.classList.remove('dark');
        }
      } else {
        // Priority 2: Check system color scheme preference
        const prefersDark = window.matchMedia('(prefers-color-scheme: dark)').matches;

        if (prefersDark) {
          // System prefers dark mode
          setThemeState('dark');
          document.documentElement.classList.add('dark');
        } else {
          // Priority 3: Default to light mode
          // This is the fallback when no saved preference exists and system has no dark mode preference
          setThemeState('light');
          document.documentElement.classList.remove('dark');
        }

        // Note: We intentionally don't save to localStorage here
        // This allows system preference to be re-evaluated on each visit
        // until the user explicitly chooses a theme via toggle
      }
    } catch (error) {
      // Fallback to light mode if localStorage is unavailable or any error occurs
      console.warn('Theme initialization error, defaulting to light mode:', error);
      setThemeState('light');
      document.documentElement.classList.remove('dark');
    }
  }, []);

  const setTheme = (newTheme: Theme) => {
    setThemeState(newTheme);
    localStorage.setItem('theme', newTheme);

    // Add smooth transition class
    document.documentElement.classList.add('transition-colors', 'duration-300');

    if (newTheme === 'dark') {
      document.documentElement.classList.add('dark');
    } else {
      document.documentElement.classList.remove('dark');
    }

    // Remove transition class after animation
    setTimeout(() => {
      document.documentElement.classList.remove('transition-colors', 'duration-300');
    }, 300);
  };

  const toggleTheme = () => {
    const newTheme = theme === 'light' ? 'dark' : 'light';
    setTheme(newTheme);
  };

  // Prevent hydration mismatch by not rendering until mounted
  if (!mounted) {
    return (
      <ThemeContext.Provider value={{ theme: 'light', toggleTheme: () => { }, setTheme: () => { } }}>
        {children}
      </ThemeContext.Provider>
    );
  }

  return (
    <ThemeContext.Provider value={{ theme, toggleTheme, setTheme }}>
      {children}
    </ThemeContext.Provider>
  );
}

export function useTheme() {
  const context = useContext(ThemeContext);
  if (context === undefined) {
    throw new Error('useTheme must be used within a ThemeProvider');
  }
  return context;
}
