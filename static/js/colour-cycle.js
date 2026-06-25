// Color cycling: gradual color transitions over 90 seconds
(function() {
  if (window.__quirksDisabled) return; // per-post override
  
  // Check if user prefers reduced motion
  const prefersReducedMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  
  // Color palettes
  const palettes = {
      warm: ['#3E2723', '#6D4C41', '#8D6E63', '#A1887F', '#BCAAA4'],
      cool: ['#1B2A41', '#274060', '#335C81', '#7EA3CC', '#BBD1EA']
  };
  
  // Randomly choose palette for this session
  const chosenPalette = Math.random() < 0.5 ? 'warm' : 'cool';
  const colors = palettes[chosenPalette];
  
  let currentIndex = 0;
  let cycleInterval = null;
  const root = document.documentElement;
  const body = document.body;
  
  function setTextColor(color) {
      root.style.setProperty('--ink', color);
      console.log('Color changed to:', color); // Debug log
  }
  
  function isLocked() {
      return body.classList.contains('locked');
  }
  
  function startColorCycle() {
      if (cycleInterval) return; // Already running
      
      // 90 seconds total ÷ 5 colors = 18 seconds per color
      const intervalMs = 18000;
      
      cycleInterval = setInterval(() => {
          if (isLocked()) {
              return; // Skip color change when locked
          }
          
          currentIndex = (currentIndex + 1) % colors.length;
          setTextColor(colors[currentIndex]);
      }, intervalMs);
      
      console.log(`Started ${chosenPalette} color cycle (${intervalMs}ms intervals)`);
  }
  
  function stopColorCycle() {
      if (cycleInterval) {
          clearInterval(cycleInterval);
          cycleInterval = null;
          console.log('Stopped color cycle');
      }
  }
  
  function initializeColors() {
      // Set initial color
      setTextColor(colors[currentIndex]);
      
      // Don't start cycling if user prefers reduced motion or is locked
      if (prefersReducedMotion || isLocked()) {
          console.log('Color cycling disabled (reduced motion or locked)');
          return;
      }
      
      startColorCycle();
  }
  
  // Monitor for lock/unlock state changes
  function watchForLockChanges() {
      const observer = new MutationObserver((mutations) => {
          mutations.forEach((mutation) => {
              if (mutation.type === 'attributes' && mutation.attributeName === 'class') {
                  if (isLocked()) {
                      stopColorCycle();
                  } else if (!prefersReducedMotion) {
                      startColorCycle();
                  }
              }
          });
      });
      
      observer.observe(body, {
          attributes: true,
          attributeFilter: ['class']
      });
      
      // Cleanup on page unload
      window.addEventListener('beforeunload', () => {
          observer.disconnect();
          stopColorCycle();
      });
  }
  
  function init() {
      initializeColors();
      watchForLockChanges();
  }
  
  // Initialize when DOM is ready
  if (document.readyState === 'loading') {
      document.addEventListener('DOMContentLoaded', init);
  } else {
      init();
  }
})();