// Font rotation: changes on every page load unless locked by user
(function() {
  if (window.__quirksDisabled) return; // per-post override

  const fonts = [
      'font-source-serif',
      'font-merriweather', 
      'font-crimson',
      'font-literata',
      'font-lora',
      'font-ibmplex'
  ];
  
  const body = document.body;
  const toggleBtn = document.getElementById('reader-toggle');
  
  // Simple storage helper that degrades gracefully
  function getStoredValue(key, fallback = null) {
      try {
          return localStorage.getItem(key) || sessionStorage.getItem(key) || fallback;
      } catch (e) {
          return fallback;
      }
  }
  
  function setStoredValue(key, value) {
      try {
          localStorage.setItem(key, value);
      } catch (e) {
          try {
              sessionStorage.setItem(key, value);
          } catch (e2) {
              // Storage not available, continue without it
          }
      }
  }
  
  function clearAllFontClasses() {
      fonts.forEach(fontClass => {
          body.classList.remove(fontClass);
      });
  }
  
  function applyFont(fontClass) {
      clearAllFontClasses();
      body.classList.add(fontClass);
      console.log('Applied font:', fontClass); // Debug log
  }
  
  function selectRandomFont() {
      return fonts[Math.floor(Math.random() * fonts.length)];
  }
  
  function initializeFonts() {
      const isLocked = getStoredValue('fontLocked') === '1';
      const savedFont = getStoredValue('chosenFont');
      
      if (isLocked && savedFont && fonts.includes(savedFont)) {
          // Use locked font
          applyFont(savedFont);
          body.classList.add('locked');
          if (toggleBtn) {
              toggleBtn.setAttribute('aria-pressed', 'true');
          }
      } else {
          // Apply random font on each page load
          const randomFont = selectRandomFont();
          applyFont(randomFont);
          setStoredValue('chosenFont', randomFont);
      }
  }
  
  function handleToggleClick() {
      const isCurrentlyLocked = body.classList.contains('locked');
      
      if (isCurrentlyLocked) {
          // Unlock: allow random fonts on future page loads
          body.classList.remove('locked');
          setStoredValue('fontLocked', '0');
          toggleBtn.setAttribute('aria-pressed', 'false');
      } else {
          // Lock: save current font as preferred
          body.classList.add('locked');
          setStoredValue('fontLocked', '1');
          toggleBtn.setAttribute('aria-pressed', 'true');
          
          // Save the currently applied font
          const currentFont = fonts.find(fontClass => body.classList.contains(fontClass));
          if (currentFont) {
              setStoredValue('chosenFont', currentFont);
          }
      }
  }
  
  // Wait for DOM and fonts to load
  function init() {
      initializeFonts();
      
      if (toggleBtn) {
          toggleBtn.addEventListener('click', handleToggleClick);
      }
  }
  
  // Initialize when DOM is ready
  if (document.readyState === 'loading') {
      document.addEventListener('DOMContentLoaded', init);
  } else {
      init();
  }
  
  // Also initialize when fonts are loaded (for better reliability)
  if (document.fonts && document.fonts.ready) {
      document.fonts.ready.then(init);
  }
})();