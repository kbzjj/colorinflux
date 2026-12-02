(() => {
  const hostId = 'influx-hero-host'
  const oldHeroSelector = 'section[data-framer-name="Hero"]'
  let hostEl = null

  function ensureMounted() {
    hostEl = hostEl || document.getElementById(hostId)
    const oldHero = document.querySelector(oldHeroSelector)
    if (!hostEl || !oldHero) return

    if (!hostEl.isConnected || hostEl.previousElementSibling !== oldHero) {
      oldHero.insertAdjacentElement('afterend', hostEl)
    }
    hostEl.hidden = false
    document.documentElement.classList.add('influx-hero-ready')
  }

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', ensureMounted, { once: true })
  } else {
    ensureMounted()
  }
  window.setInterval(ensureMounted, 700)
})()
