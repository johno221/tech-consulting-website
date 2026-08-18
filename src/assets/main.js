(function () {
  var root = document.documentElement;
  var toggle = document.getElementById('themeToggle');

  function currentTheme() {
    return root.getAttribute('data-theme') === 'dark' ? 'dark' : 'light';
  }

  function syncToggle() {
    if (toggle) toggle.setAttribute('aria-pressed', currentTheme() === 'dark' ? 'true' : 'false');
  }

  syncToggle();

  if (toggle) {
    toggle.addEventListener('click', function () {
      var next = currentTheme() === 'dark' ? 'light' : 'dark';
      root.setAttribute('data-theme', next);
      try {
        localStorage.setItem('theme', next);
      } catch (e) {}
      syncToggle();
    });
  }

  var clockTime = document.getElementById('clockTime');
  if (clockTime && window.Intl && Intl.DateTimeFormat) {
    var formatter = new Intl.DateTimeFormat('sk-SK', {
      hour: '2-digit',
      minute: '2-digit',
      second: '2-digit',
      hour12: false,
      timeZone: 'Europe/Bratislava'
    });
    var tick = function () {
      clockTime.textContent = formatter.format(new Date());
    };
    tick();
    setInterval(tick, 1000);
  }
})();
