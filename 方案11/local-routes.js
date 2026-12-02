/* Keep links outside the approved seven-page scope on the original site. */
(() => {
 const original = 'https://rankup-content-agency.framer.website';
 const allowed = new Set(["/", "/blogs", "/terms-policy/terms-and-conditions", "/terms-policy/privacy-policy", "/blogs/why-most-campaigns-fail-(and-how-to-fix-them)", "/blogs/the-modern-marketing-stack-every-agency-needs", "/blogs/how-smart-agencies-turn-traffic-into-revenue"]);
 function outside(link) {
  if (!link?.getAttribute('href')) return null;
  const url = new URL(link.href, location.href);
  if (![location.origin, original].includes(url.origin)) return null;
  if (allowed.has(url.pathname.replace(/\/$/, '') || '/')) return null;
  return original + url.pathname + url.search + url.hash;
 }
 function normalize() {
  for (const link of document.querySelectorAll('a[href]')) {
   const target = outside(link);
   if (target && link.href !== target) link.href = target;
  }
 }
 document.addEventListener('DOMContentLoaded', () => {
  normalize();
  new MutationObserver(normalize).observe(document.documentElement,
    {childList:true,subtree:true,attributes:true,attributeFilter:['href']});
 });
 document.addEventListener('click', event => {
  const link = event.target.closest('a[href]');
  const target = outside(link);
  if (!target || event.button !== 0 || event.metaKey || event.ctrlKey || event.shiftKey || event.altKey) return;
  event.preventDefault();
  event.stopImmediatePropagation();
  if (link.target === '_blank') window.open(target, '_blank', 'noopener');
  else location.assign(target);
 }, true);
})();
