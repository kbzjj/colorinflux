(() => {
  const hostId = 'influx-story-sections'
  const anchorId = 'our-mission'
  let hostEl = null
  let scheduleLineUpdate

  function initialiseLineReveal() {
    const sections = Array.from(hostEl.querySelectorAll('.influx-feature'), section => ({
      section,
      // The pink loop extends into the lower half of the UGC section.
      end: section.classList.contains('influx-feature--ugc') ? -0.32 : 0.4,
    }))
    let frame = null

    function updateLines() {
      frame = null
      const viewportHeight = window.innerHeight
      const start = viewportHeight * 0.9
      const positions = sections.map(({ section }) => section.getBoundingClientRect().top)

      sections.forEach(({ section, end }, index) => {
        const distance = start - viewportHeight * end
        const progress = Math.min(1, Math.max(0, (start - positions[index]) / distance))
        section.style.setProperty('--line-hidden-fraction', 1 - progress)
      })
    }

    scheduleLineUpdate = () => {
      if (frame === null) frame = window.requestAnimationFrame(updateLines)
    }

    window.addEventListener('scroll', scheduleLineUpdate, { passive: true })
    window.addEventListener('resize', scheduleLineUpdate)
    updateLines()
    hostEl.classList.add('is-motion-ready')
  }

  function ensureMounted() {
    hostEl = hostEl || document.getElementById(hostId)
    const anchor = document.getElementById(anchorId)
    if (!hostEl || !anchor) return

    // Framer owns the hydrated React tree. Keep the static content outside
    // that tree until it is stable, then insert it after the mission section.
    const needsMount = !hostEl.isConnected || hostEl.previousElementSibling !== anchor
    if (needsMount) {
      anchor.insertAdjacentElement('afterend', hostEl)
    }
    hostEl.hidden = false
    hostEl.dataset.mounted = 'true'
    hostEl.querySelectorAll('video').forEach(video => {
      video.muted = true
      const playAttempt = video.play()
      if (playAttempt) playAttempt.catch(() => {})
    })
    if (!scheduleLineUpdate) initialiseLineReveal()
    else if (needsMount) scheduleLineUpdate()
  }

  // Reconcile after hydration and after any client-side route restoration.
  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', ensureMounted, { once: true })
  } else {
    ensureMounted()
  }
  window.setInterval(ensureMounted, 700)
})()
